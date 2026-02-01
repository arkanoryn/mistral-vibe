#!/usr/bin/env python3

import sys
import os
from pathlib import Path

# Add the vibe module to the path
sys.path.insert(0, '/home/arkanoryn/Code/mistral-vibe')

from vibe.core.paths.config_paths import unlock_config_paths
from vibe.core.config import VibeConfig
from vibe.core.agent_loop import AgentLoop
from vibe.core.system_prompt import get_universal_system_prompt

def debug_universal_prompt():
    print("=== Debug Universal Prompt ===")
    
    # Unlock config paths first
    unlock_config_paths()
    
    try:
        # Load the base config
        base_config = VibeConfig()
        print(f"Base config loaded successfully")
        
        # Create agent loop with nyxara agent
        agent_loop = AgentLoop(base_config, agent_name="nyxara")
        print(f"Agent loop created with nyxara agent")
        
        # Check the merged config
        merged_config = agent_loop.config
        print(f"Merged config system prompt ID: {merged_config.system_prompt_id}")
        
        # Check the base system prompt
        base_system_prompt = merged_config.system_prompt
        print(f"Base system prompt length: {len(base_system_prompt)}")
        print(f"Base system prompt preview: {base_system_prompt[:100]}...")
        
        # Now call get_universal_system_prompt with the same parameters
        universal_prompt = get_universal_system_prompt(
            agent_loop.tool_manager,
            merged_config,
            agent_loop.skill_manager,
            agent_loop.agent_manager
        )
        
        print(f"\n=== Universal System Prompt ===")
        print(f"Universal prompt length: {len(universal_prompt)}")
        print(f"Universal prompt preview: {universal_prompt[:200]}...")
        
        # Check if it contains Nyxara-specific content
        if "Nyxara" in universal_prompt:
            print("✓ Universal prompt contains Nyxara-specific content")
        else:
            print("✗ Universal prompt does NOT contain Nyxara-specific content")
            
    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    debug_universal_prompt()