import json
import sys
import os
import time

def load_tree(filepath):
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            nodes_list = json.load(f)
        tree = {}
        for node in nodes_list:
            tree[node['id']] = node
        return tree
    except Exception as e:
        print(f"Error loading tree: {e}")
        sys.exit(1)

def print_slow(text, delay=0.01):
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)
    print()

def main():
    tree = load_tree("reflection-tree.json")
    
    # State tracking
    current_node_id = "START"
    signals = {"locus": [], "orientation": [], "radius": []}
    answers = []
    
    print("\n" + "="*50)
    print("      DAILY REFLECTION TREE      ")
    print("="*50 + "\n")
    
    # Optional Validation (ensure START exists)
    if "START" not in tree:
        # Fallback to first bridge if START not found
        for node_id, node in tree.items():
            if node['type'] == 'bridge':
                current_node_id = node_id
                break

    while current_node_id:
        if current_node_id not in tree:
            print(f"\n[Error] Reached a broken link: {current_node_id}")
            break
            
        node = tree[current_node_id]
        
        if node['type'] == 'bridge':
            print_slow(f"\n>> {node['text']}")
            current_node_id = node['next']
            time.sleep(0.5)
            
        elif node['type'] == 'reflection':
            print_slow(f"\n--- {node['text']} ---", 0.02)
            current_node_id = node['next']
            time.sleep(1)
            
        elif node['type'] == 'summary':
            print("\n" + "="*50)
            print_slow(node['text'])
            print("\nProfile Summary Based on Gathered Signals:")
            
            # Count signals
            summary_stats = {
                "Victim (External)": signals["locus"].count("axis1:external"),
                "Victor (Internal)": signals["locus"].count("axis1:internal"),
                "Entitlement": signals["orientation"].count("axis2:entitlement"),
                "Contribution": signals["orientation"].count("axis2:contribution"),
                "Self-focused": signals["radius"].count("axis3:self"),
                "Others-focused": signals["radius"].count("axis3:altro"),
            }
            
            for k, v in summary_stats.items():
                if v > 0:
                    print(f" - {k}: {v}")
                    
            print("\nThank you for taking the time to reflect.")
            print("="*50 + "\n")
            current_node_id = None
            
        elif node['type'] == 'question':
            print(f"\nQuestion: {node['text']}")
            for idx, opt in enumerate(node['options']):
                print(f"  {idx + 1}. {opt}")
                
            # Assume choices map exactly to the NEXT node which is a decision node
            # The decision node will expect the text, we parse input for index
            decision_id = f"{node['id'].split('_')[0]}_D{node['id'].split('_Q')[1]}"
            choice = -1
            while True:
                try:
                    user_input = input("\nSelect an option (number): ")
                    choice = int(user_input) - 1
                    if 0 <= choice < len(node['options']):
                        break
                    print("Invalid selection. Try again.")
                except ValueError:
                    print("Please enter a valid number.")
                    
            selected_option_text = node['options'][choice]
            answers.append({
                "question": node['text'],
                "answer": selected_option_text
            })
            
            current_node_id = decision_id
            
        elif node['type'] == 'decision':
            # This type doesn't print anything, it routes instantly based on the last answer
            last_answer = answers[-1]['answer']
            routed = False
            for rule in node['rules']:
                if last_answer in rule['if']:
                    current_node_id = rule['goto']
                    
                    if 'signal' in rule:
                        sig = rule['signal']
                        if 'axis1' in sig:
                            signals['locus'].append(sig)
                        elif 'axis2' in sig:
                            signals['orientation'].append(sig)
                        elif 'axis3' in sig:
                            signals['radius'].append(sig)
                            
                    routed = True
                    break
            
            if not routed:
                print(f"[Error] Node {node['id']} failed to route answer: '{last_answer}'")
                break

if __name__ == "__main__":
    main()
