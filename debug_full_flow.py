#!/usr/bin/env python3

import sys
import os
from pathlib import Path

# Add the vibe module to the path
sys.path.insert(0, '/home/arkanoryn/Code/mistral-vibe')

from vibe.core.paths.config_paths import unlock_config_paths
from vibe.core.config import VibeConfig
from vibe.core.agents.manager import AgentManager

def debug_full_flow():
    print("=== Debug Full Flow ===")
    
    # Unlock config paths first
    unlock_config_paths()
    
    try:
        # Load the base config
        base_config = VibeConfig()
        print(f"Base config loaded successfully")
        print(f"Base system prompt ID: {base_config.system_prompt_id}")
        
        # Create agent manager with nyxara agent
        agent_manager = AgentManager(lambda: base_config, initial_agent="nyxara")
        print(f"Agent manager created with nyxara agent")
        
        # Check available agents
        print(f"Available agents: {list(agent_manager.available_agents.keys())}")
        
        # Check active profile
        print(f"Active profile: {agent_manager.active_profile.name}")
        print(f"Active profile overrides: {agent_manager.active_profile.overrides}")
        
        # Get the merged config
        merged_config = agent_manager.config
        print(f"Merged config system prompt ID: {merged_config.system_prompt_id}")
        
        # Try to load the system prompt
        print(f"\n=== Loading System Prompt ===")
        system_prompt = merged_config.system_prompt
        print(f"System prompt loaded successfully")
        print(f"System prompt length: {len(system_prompt)}")
        print(f"System prompt preview: {system_prompt[:200]}...")
        
    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    debug_full_flow()