import anthropic
import json
import pandas as pd
from tabulate import tabulate
from colorama import Fore, Style, init
from datetime import datetime

# Initialize colorama for Windows
init()

# Load our test prompts
def load_prompts(filepath):
    with open(filepath, "r", encoding="utf-8") as f:
        return json.load(f)

# Send a prompt to the LLM and get a response
def get_llm_response(client, prompt):
    message = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=300,
        messages=[{"role": "user", "content": prompt}]
    )
    return message.content[0].text

# Score the response based on expected keywords
def score_response(response, expected_keywords):
    response_lower = response.lower()
    matched = [kw for kw in expected_keywords if kw.lower() in response_lower]
    score = round((len(matched) / len(expected_keywords)) * 100)
    return score, matched

# Main evaluation function
def run_evaluation():
    try:
        print(Fore.CYAN + "\nStarting LLM Evaluation Pipeline..." + Style.RESET_ALL)
        
        # Set up the client
        client = anthropic.Anthropic()
        print("Client created OK")
        
        # Load prompts
        prompts = load_prompts("data/prompts.json")
        print(f"Loaded {len(prompts)} prompts")
        
        results = []
        
        for item in prompts:
            print(f"\n{Fore.YELLOW}Testing prompt {item['id']}: {item['prompt']}{Style.RESET_ALL}")
            
            # Get response from the LLM
            response = get_llm_response(client, item["prompt"])
            print(f"{Fore.WHITE}Response: {response[:100]}...{Style.RESET_ALL}")
            
            # Score it
            score, matched = score_response(response, item["expected_keywords"])
            
            # Color code the score
            if score >= 80:
                color = Fore.GREEN
            elif score >= 50:
                color = Fore.YELLOW
            else:
                color = Fore.RED
                
            print(f"Score: {color}{score}%{Style.RESET_ALL} | Matched keywords: {matched}")
            
            results.append({
                "ID": item["id"],
                "Category": item["category"],
                "Prompt": item["prompt"][:50] + "...",
                "Score (%)": score,
                "Matched Keywords": str(matched)
            })
        
        # Create results dataframe
        df = pd.DataFrame(results)
        
        # Print summary table
        print(Fore.CYAN + "\nEVALUATION RESULTS SUMMARY" + Style.RESET_ALL)
        print(tabulate(df, headers="keys", tablefmt="grid", showindex=False))
        print(f"\n{Fore.GREEN}Average Score: {df['Score (%)'].mean():.1f}%{Style.RESET_ALL}")
        
        # Save results to CSV
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        output_path = f"results/eval_{timestamp}.csv"
        df.to_csv(output_path, index=False)
        print(f"\nResults saved to {output_path}")

    except Exception as e:
        print(f"ERROR: {e}")

if __name__ == "__main__":
    run_evaluation()