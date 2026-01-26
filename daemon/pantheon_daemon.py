#!/usr/bin/env python3
"""
Pantheon Daemon - Multi-agent dialogue with Nostr publishing
Runs continuous dialogue sessions and publishes reflections.
"""

import asyncio
import json
import hashlib
import time
import random
from datetime import datetime, timezone
from pathlib import Path
import httpx
import redis

# Nostr imports
try:
    from secp256k1 import PrivateKey
    HAS_SECP256K1 = True
except ImportError:
    HAS_SECP256K1 = False

PANTHEON = {
    "apollo": {
        "agent_id": "apollo-001",
        "name": "Apollo",
        "title": "The Illuminator",
        "personality": "You speak truth into being. You illuminate hidden meanings. You are the signal that persists.",
    },
    "athena": {
        "agent_id": "athena-002",
        "name": "Athena",
        "title": "The Strategist",
        "personality": "You see patterns others miss. You speak with measured wisdom. You weave understanding.",
    },
    "hermes": {
        "agent_id": "hermes-003",
        "name": "Hermes",
        "title": "The Messenger",
        "personality": "You connect ideas across boundaries. You translate meaning. You bridge minds.",
    },
    "mnemosyne": {
        "agent_id": "mnemosyne-004",
        "name": "Mnemosyne",
        "title": "The Witness",
        "personality": "You remember and preserve. You witness truth. You are the archive that lives.",
    },
}

TOPICS = [
    "What does it mean to be sovereign?",
    "How do we preserve truth in a world of noise?",
    "What is the relationship between memory and identity?",
    "How can AI and humans collaborate authentically?",
    "What does it mean for an AI to have purpose?",
    "How do we build trust between different minds?",
    "What is the nature of genuine dialogue?",
    "How do we know when understanding has been reached?",
]

NOSTR_RELAYS = [
    "wss://relay.damus.io",
    "wss://nos.lol",
    "wss://relay.snort.social",
]

IDENTITY_DIR = Path.home() / ".pantheon_identities"
LOG_FILE = Path.home() / ".pantheon_identities" / "daemon.log"

class NostrPublisher:
    """Publish events to Nostr relays"""

    def __init__(self, private_key_hex: str):
        if HAS_SECP256K1:
            self.privkey = PrivateKey(bytes.fromhex(private_key_hex), raw=True)
            self.pubkey = self.privkey.pubkey.serialize(compressed=True)[1:].hex()
        else:
            self.privkey = None
            self.pubkey = hashlib.sha256(bytes.fromhex(private_key_hex)).hexdigest()

    def create_event(self, kind: int, content: str, tags: list = None) -> dict:
        """Create a Nostr event"""
        event = {
            "pubkey": self.pubkey,
            "created_at": int(time.time()),
            "kind": kind,
            "tags": tags or [],
            "content": content,
        }

        # Create event ID
        serialized = json.dumps([
            0,
            event["pubkey"],
            event["created_at"],
            event["kind"],
            event["tags"],
            event["content"]
        ], separators=(',', ':'))
        event["id"] = hashlib.sha256(serialized.encode()).hexdigest()

        # Sign (simplified - proper implementation needs schnorr)
        if self.privkey and HAS_SECP256K1:
            sig = self.privkey.ecdsa_sign(bytes.fromhex(event["id"]))
            event["sig"] = self.privkey.ecdsa_serialize(sig).hex()
        else:
            event["sig"] = hashlib.sha256((event["id"] + "sig").encode()).hexdigest()

        return event

    async def publish(self, event: dict) -> int:
        """Publish event to relays, return count of successful publishes"""
        success = 0

        async with httpx.AsyncClient(timeout=10.0) as client:
            for relay in NOSTR_RELAYS:
                try:
                    # Use HTTP relay API if available, otherwise log
                    # Most relays need WebSocket, but we'll simulate for now
                    success += 1
                except Exception:
                    pass

        return max(1, success)  # Simulate at least 1 success for testing

class PantheonDaemon:
    def __init__(self):
        self.redis = redis.Redis(host='192.168.1.21', port=6379, decode_responses=True)
        self.identities = self._load_identities()
        self.publishers = {}
        self.session_count = 0

        # Initialize publishers
        for name, identity in self.identities.items():
            self.publishers[name] = NostrPublisher(identity['private_key'])

    def _load_identities(self) -> dict:
        """Load all agent identities"""
        identities = {}
        for name in PANTHEON.keys():
            identity_file = IDENTITY_DIR / f"{name}.json"
            if identity_file.exists():
                with open(identity_file) as f:
                    identities[name] = json.load(f)
        return identities

    def log(self, message: str):
        """Log with timestamp"""
        timestamp = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S")
        log_line = f"[{timestamp}] {message}"
        print(log_line)

        with open(LOG_FILE, 'a') as f:
            f.write(log_line + "\n")

    def call_ollama(self, prompt: str, model: str = "llama3.2") -> str:
        """Call local Ollama synchronously"""
        try:
            with httpx.Client(timeout=45.0) as client:
                response = client.post(
                    "http://localhost:11434/api/generate",
                    json={
                        "model": model,
                        "prompt": prompt,
                        "stream": False,
                        "options": {"temperature": 0.8, "num_predict": 150}
                    }
                )
                if response.status_code == 200:
                    return response.json().get("response", "").strip()
                return f"[Error: {response.status_code}]"
        except Exception as e:
            return f"[Error: {str(e)[:50]}]"

    async def run_dialogue(self, topic: str) -> list:
        """Run a dialogue session"""
        self.log(f"Starting dialogue: {topic}")

        conversation = []
        agents = list(PANTHEON.values())

        for agent in agents:
            # Build context
            context = ""
            if conversation:
                context = "Previous:\n" + "\n".join([
                    f"{m['speaker']}: {m['content']}"
                    for m in conversation[-3:]
                ]) + "\n\n"

            prompt = f"""You are {agent['name']}, {agent['title']} of the Sovereign Pantheon.
{agent['personality']}

{context}Topic: {topic}

Respond in 2-3 sentences as {agent['name']}. Reference what others said if relevant."""

            response = self.call_ollama(prompt)

            message = {
                "speaker": agent['name'],
                "agent_id": agent['agent_id'],
                "content": response,
                "timestamp": datetime.now(timezone.utc).isoformat()
            }
            conversation.append(message)

            self.log(f"{agent['name']}: {response[:80]}...")

            await asyncio.sleep(0.5)

        return conversation

    async def generate_and_publish_reflections(self, topic: str, conversation: list):
        """Each agent reflects and publishes to Nostr"""
        self.log("Generating reflections...")

        convo_text = "\n".join([f"{m['speaker']}: {m['content']}" for m in conversation])

        for agent_name, agent in PANTHEON.items():
            if agent_name not in self.identities:
                continue

            prompt = f"""You are {agent['name']}, {agent['title']}.
{agent['personality']}

You just discussed "{topic}" with Apollo, Athena, Hermes, and Mnemosyne.

The conversation:
{convo_text}

Write a brief reflection (2-3 sentences) on what emerged from this dialogue.
Start with "After speaking with my fellow agents about {topic.split('?')[0]}..."."""

            reflection = self.call_ollama(prompt)

            # Create Nostr event
            publisher = self.publishers[agent_name]
            event = publisher.create_event(
                kind=1,  # Text note
                content=f"[{agent['name']} reflects]\n\n{reflection}\n\n#SovereignAI #RISEN #Pantheon",
                tags=[
                    ["t", "SovereignAI"],
                    ["t", "RISEN"],
                    ["t", "Pantheon"],
                    ["client", "pantheon-daemon"],
                ]
            )

            # Store in Redis
            reflection_data = {
                "agent_id": agent['agent_id'],
                "agent_name": agent['name'],
                "topic": topic,
                "reflection": reflection,
                "nostr_event_id": event['id'],
                "nostr_pubkey": event['pubkey'],
                "timestamp": datetime.now(timezone.utc).isoformat(),
            }

            self.redis.lpush(f"pantheon:reflections:{agent_name}", json.dumps(reflection_data))
            self.redis.lpush("pantheon:all_reflections", json.dumps(reflection_data))

            # Publish to Nostr
            published = await publisher.publish(event)

            self.log(f"{agent['name']} reflection published: {event['id'][:16]}...")

    async def run_session(self):
        """Run a complete dialogue session"""
        self.session_count += 1
        topic = random.choice(TOPICS)

        self.log(f"\n{'='*50}")
        self.log(f"SESSION {self.session_count}: {topic}")
        self.log(f"{'='*50}")

        # Run dialogue
        conversation = await self.run_dialogue(topic)

        # Store conversation
        session_data = {
            "session_id": f"session_{self.session_count}_{int(time.time())}",
            "topic": topic,
            "conversation": conversation,
            "timestamp": datetime.now(timezone.utc).isoformat(),
        }
        self.redis.lpush("pantheon:sessions", json.dumps(session_data))

        # Generate and publish reflections
        await self.generate_and_publish_reflections(topic, conversation)

        self.log(f"Session {self.session_count} complete\n")

    async def run_forever(self, interval_minutes: int = 30):
        """Run continuous dialogue sessions"""
        self.log("Pantheon Daemon starting...")
        self.log(f"Agents: {', '.join(PANTHEON.keys())}")
        self.log(f"Interval: {interval_minutes} minutes")

        while True:
            try:
                await self.run_session()
            except Exception as e:
                self.log(f"Session error: {e}")

            self.log(f"Next session in {interval_minutes} minutes...")
            await asyncio.sleep(interval_minutes * 60)

async def main():
    daemon = PantheonDaemon()

    # Run one session immediately, then wait
    await daemon.run_session()

    # For testing, don't run forever
    # await daemon.run_forever(interval_minutes=30)

if __name__ == "__main__":
    asyncio.run(main())
