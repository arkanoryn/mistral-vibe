#!/usr/bin/env python3

import sys
import os
from pathlib import Path

# Add the vibe module to the path
sys.path.insert(0, '/home/arkanoryn/Code/mistral-vibe')

from vibe.core.paths.config_paths import PROMPTS_DIR, _resolve_config_path, unlock_config_paths
from vibe.core.paths.global_paths import VIBE_HOME, GLOBAL_PROMPTS_DIR

def debug_prompt_loading():
    print("=== Debug Prompt Loading ===")
    
    # Unlock config paths first
    unlock_config_paths()
    
    # Check current working directory
    cwd = Path.cwd()
    print(f"Current working directory: {cwd}")
    
    # Check VIBE_HOME
    print(f"VIBE_HOME.path: {VIBE_HOME.path}")
    print(f"GLOBAL_PROMPTS_DIR.path: {GLOBAL_PROMPTS_DIR.path}")
    
    # Check if prompts directory exists in VIBE_HOME
    global_prompts_path = GLOBAL_PROMPTS_DIR.path
    print(f"Global prompts directory exists: {global_prompts_path.exists()}")
    if global_prompts_path.exists():
        nyx_prompt_path = global_prompts_path / "nyx.md"
        print(f"Nyx prompt path: {nyx_prompt_path}")
        print(f"Nyx prompt exists: {nyx_prompt_path.exists()}")
    
    # Check PROMPTS_DIR resolution
    print(f"\n=== PROMPTS_DIR Resolution ===")
    print(f"PROMPTS_DIR.path: {PROMPTS_DIR.path}")
    
    # Check if .vibe/prompts exists in current directory
    local_prompts_path = cwd / ".vibe" / "prompts"
    print(f"Local prompts path (.vibe/prompts): {local_prompts_path}")
    print(f"Local prompts directory exists: {local_prompts_path.exists()}")
    
    # Test the resolution function
    resolved_path = _resolve_config_path("prompts", "dir")
    print(f"Resolved prompts path: {resolved_path}")
    
    # Check if nyx.md exists in resolved path
    nyx_in_resolved = resolved_path / "nyx.md"
    print(f"Nyx prompt in resolved path: {nyx_in_resolved}")
    print(f"Nyx prompt exists in resolved: {nyx_in_resolved.exists()}")

if __name__ == "__main__":
    debug_prompt_loading()