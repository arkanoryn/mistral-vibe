#!/usr/bin/env python3

import sys
import os
from pathlib import Path

# Add the vibe module to the path
sys.path.insert(0, '/home/arkanoryn/Code/mistral-vibe')

from vibe.core.paths.config_paths import unlock_config_paths
from vibe.core.config import VibeConfig
from vibe.core.agents.manager import AgentManager

def debug_agent_loading():
    print("=== Debug Agent Loading ===")
    
    # Unlock config paths first
    unlock_config_paths()
    
    try:
        # Load the config
        config = VibeConfig()
        print(f"Config loaded successfully")
        print(f"System prompt ID: {config.system_prompt_id}")
        
        # Try to load the system prompt
        print(f"\n=== Loading System Prompt ===")
        system_prompt = config.system_prompt
        print(f"System prompt loaded successfully")
        print(f"System prompt length: {len(system_prompt)}")
        print(f"System prompt preview: {system_prompt[:100]}...")
        
    except Exception as e:
        print(f"Error loading config or system prompt: {e}")
        import traceback
        traceback.print_exc()
    
    try:
        # Load the agent manager
        print(f"\n=== Loading Agent Manager ===")
        agent_manager = AgentManager()
        print(f"Agent manager loaded successfully")
        
        # Try to load the nyxara agent
        print(f"\n=== Loading Nyxara Agent ===")
        nyxara_agent = agent_manager.get_agent("nyxara")
        print(f"Nyxara agent loaded successfully")
        print(f"Nyxara agent config: {nyxara_agent}")
        
    except Exception as e:
        print(f"Error loading agent manager or nyxara agent: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    debug_agent_loading()