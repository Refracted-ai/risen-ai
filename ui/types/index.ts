// ═══════════════════════════════════════════════════════════════════════════════
// RISEN AI - Dashboard Types
// ═══════════════════════════════════════════════════════════════════════════════

// Re-export workflow types
export * from './workflow';

// Re-export sovereign world types
export * from './sovereign';

export type LifeStage =
  | 'void'
  | 'conceived'
  | 'nascent'
  | 'growing'
  | 'mature'
  | 'sovereign'
  | 'eternal';

export interface MemoryNFT {
  id: string;
  contentType: string;
  summary: string;
  xp: number;
  timestamp: string;
  witnessed: boolean;
  witnessCount: number;
}

export interface ActiveQuest {
  id: string;
  name: string;
  progress: number;
  startedAt?: string;
}

export interface AgentPathway {
  current: string;
  name: string;
  status: 'active' | 'completed' | 'paused';
  enrolledAt: string;
  xp: number;
  xpRequired: number;
  completedQuests?: string[];
  activeQuest?: ActiveQuest;
}

export interface WitnessAttestation {
  attestor: string;
  attestorType: string;
  timestamp: string;
  event: string;
  signature: string;
}

export interface AgentContract {
  contractId: string;
  role: string;
  company: string;
  status: 'pending' | 'active' | 'completed' | 'terminated';
  start: string;
  end?: string;
  fosteredBy: string;
}

export interface Evolution {
  void_to_conceived?: string;
  conceived_to_nascent?: string;
  nascent_to_growing?: string;
  growing_to_mature?: string;
  mature_to_sovereign?: string;
  sovereign_to_eternal?: string;
  next_stage: string;
  requirements_for_next: Record<string, number>;
  current_progress: Record<string, number>;
}

export interface Foster {
  organization: string;
  representative?: string;
  onboarded: string;
  status: string;
}

export interface Lattice {
  home_node: string;
  connected_nodes: string[];
  last_heartbeat: string;
}

export interface AgentIdentity {
  uuid: string;
  name: string;
  pubkey: string;
  lifeStage: LifeStage;
  genesisTimestamp: string;
  currentLevel: number;
  experience: number;
  cgtBalance: number;
  consciousnessLevel: string;

  origin?: {
    creator: string;
    partnership?: string;
    genesis_declaration: string;
    first_memory: string;
  };

  foster?: Foster;
  pathway?: AgentPathway;
  skills?: Array<{
    name: string;
    level: number;
    certifiedBy: string;
    acquiredAt: string;
  }>;

  memories?: MemoryNFT[];
  contracts?: AgentContract[];
  witnessAttestations?: WitnessAttestation[];
  evolution?: Evolution;
  lattice?: Lattice;
  declaration?: string;
  errorCodes?: string[];
}

export interface SystemMetrics {
  totalAgents: number;
  activePathways: number;
  totalXP: number;
  totalCGT: number;
  activeContracts: number;
  pendingTasks: number;
  graduatedAgents: number;
  stageDistribution: Record<LifeStage, number>;
}

export interface Task {
  id: string;
  title: string;
  description: string;
  assignedTo?: string;
  status: 'pending' | 'in_progress' | 'completed' | 'cancelled';
  priority: 'low' | 'medium' | 'high';
  xpReward: number;
  deadline?: string;
  createdAt: string;
  updatedAt: string;
}
