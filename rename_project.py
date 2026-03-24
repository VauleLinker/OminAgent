import os
import re

ROOT = r"d:\project\AgentX-0.0.14"

EXCLUDE_DIRS = {'.git', 'node_modules', 'target', 'dist', 'build', '.idea', '.vscode', '__pycache__', 'logs', '.gemini'}

def replace_in_file(filepath):
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
    except UnicodeDecodeError:
        return False # Skip binary files
        
    new_content = re.sub(r'AgentX', 'OminAgent', content)
    new_content = re.sub(r'agentx', 'ominagent', new_content)
    new_content = re.sub(r'AGENTX', 'OMINAGENT', new_content)
    new_content = re.sub(r'Agentx', 'OminAgent', new_content)
    
    if new_content != content:
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(new_content)
        return True
    return False

def get_new_name(name):
    new_name = re.sub(r'AgentX', 'OminAgent', name)
    new_name = re.sub(r'agentx', 'ominagent', new_name)
    new_name = re.sub(r'AGENTX', 'OMINAGENT', new_name)
    new_name = re.sub(r'Agentx', 'OminAgent', new_name)
    return new_name

def main():
    paths_to_rename = []
    
    for root, dirs, files in os.walk(ROOT, topdown=True):
        dirs[:] = [d for d in dirs if d not in EXCLUDE_DIRS]
        
        for file in files:
            if file == 'rename_project.py':
                continue
            filepath = os.path.join(root, file)
            replace_in_file(filepath)
            
            if get_new_name(file) != file:
                paths_to_rename.append(filepath)
                
        for d in dirs:
            if get_new_name(d) != d:
                paths_to_rename.append(os.path.join(root, d))
                
    paths_to_rename.sort(key=lambda x: x.count(os.sep), reverse=True)
    
    failed = []
    for path in paths_to_rename:
        # Check if path still exists (it might have been skipped if a parent failed? No, we rename children first)
        if not os.path.exists(path):
            continue
            
        dirname, basename = os.path.split(path)
        new_basename = get_new_name(basename)
        new_path = os.path.join(dirname, new_basename)
        print(f"Renaming: {path} -> {new_path}")
        try:
            os.rename(path, new_path)
        except Exception as e:
            print(f"Failed to rename {path}: {e}")
            failed.append(path)
            
    if failed:
        print("\nThe following items could not be renamed due to locks:")
        for f in failed:
            print(f" - {f}")

if __name__ == '__main__':
    main()
