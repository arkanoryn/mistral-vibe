#!/usr/bin/env python3

import sys
import os
from pathlib import Path

# Add the vibe module to the path
sys.path.insert(0, '/home/arkanoryn/Code/mistral-vibe')

from vibe.core.paths.config_paths import unlock_config_paths
from vibe.core.config import VibeConfig
from vibe.core.agent_loop import AgentLoop

def debug_agent_loop():
    print("=== Debug Agent Loop ===")
    
    # Unlock config paths first
    unlock_config_paths()
    
    try:
        # Load the base config
        base_config = VibeConfig()
        print(f"Base config loaded successfully")
        print(f"Base system prompt ID: {base_config.system_prompt_id}")
        
        # Create agent loop with nyxara agent
        agent_loop = AgentLoop(base_config, agent_name="nyxara")
        print(f"Agent loop created with nyxara agent")
        
        # Check the merged config
        merged_config = agent_loop.config
        print(f"Merged config system prompt ID: {merged_config.system_prompt_id}")
        
        # Check the system prompt
        print(f"\n=== System Prompt ===")
        system_prompt = merged_config.system_prompt
        print(f"System prompt length: {len(system_prompt)}")
        print(f"System prompt preview: {system_prompt[:200]}...")
        
        # Check if it contains Nyxara-specific content
        if "Nyxara" in system_prompt:
            print("✓ System prompt contains Nyxara-specific content")
        else:
            print("✗ System prompt does NOT contain Nyxara-specific content")
            
        # Check the messages
        print(f"\n=== Messages ===")
        print(f"Number of messages: {len(agent_loop.messages)}")
        if agent_loop.messages:
            system_message = agent_loop.messages[0]
            print(f"System message role: {system_message.role}")
            print(f"System message content length: {len(system_message.content)}")
            print(f"System message preview: {system_message.content[:200]}...")
            
            if "Nyxara" in system_message.content:
                print("✓ System message contains Nyxara-specific content")
            else:
                print("✗ System message does NOT contain Nyxara-specific content")
        
    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    debug_agent_loop()