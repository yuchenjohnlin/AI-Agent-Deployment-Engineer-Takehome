import os
import openai
# from utils import load_jsonl, save_response, build_prompt, parse_judge_response
from utils import *

"""
Before submitting the assignment, describe here in a few sentences what you would have built next if you spent 2 more hours on this project:

"""
# For testing 
# ------------------------------------- Define the input and output files -------------------------------------
DATA_FILE = "stories.jsonl"
RESPONSE_DIR = "responses"
TEMPLATE_DIR = "prompt"
JUDGE_DIR = "judges"

os.makedirs(RESPONSE_DIR, exist_ok=True)
os.makedirs(JUDGE_DIR, exist_ok=True)

def call_model(prompt: str, max_tokens=3000, temperature=0.1) -> str:
    openai.api_key = os.getenv("OPENAI_API_KEY") # please use your own openai api key here.
    resp = openai.ChatCompletion.create(
        model="gpt-3.5-turbo",
        messages=[{"role": "user", "content": prompt}],
        stream=False,
        max_tokens=max_tokens,
        temperature=temperature,
    )
    return resp.choices[0].message["content"]  # type: ignore

# example request is put into the input jsonl file
# example_requests = "A story about a girl named Alice and her best friend Bob, who happens to be a cat."

def generate_story(request, model, prompt, tok, temp, save=False):
    # build prompt
    template_path = os.path.join(TEMPLATE_DIR, prompt)
    user_prompt = build_prompt(template_path, request = request['user'], category=request['category'])
    print(user_prompt)

    # generate response
    try:
        print(f"Generating response for {request['id']} ({request['category']}) using {model}...")
        response = call_model(user_prompt, tok, temp)
        # print(response)
        print("Story Length : ", len(response.split()) )
        if save:
            # build output file 
            response_file = f"{request['id']}_{request['category']}_{prompt}_{model}_{tok}_{temp}.txt"
            output_path = os.path.join(RESPONSE_DIR, response_file)
            save_response(output_path, response)

    except Exception as e:
        print(f"Error generating {response_file}: {e}")
        response = ""
    
    return response

def generate_judge(story, request, model, prompt,tok, temp, save=False):

    # build judge prompt
    prompt_file = "judge"
    template_path = os.path.join(TEMPLATE_DIR, prompt_file)
    judge_prompt = build_prompt(template_path, story_text=story)

    try:
        print(f"Generating judge for {request['id']} ({request['category']}) using {model}...")
        response = call_model(judge_prompt)
        # print(response)
        print("Story Length : ", len(response.split()) )

        if save:
            # build output file 
            response_file = f"{request['id']}_{request['category']}_{prompt}_{model}_{tok}_{temp}.txt"
            output_path = os.path.join(JUDGE_DIR, response_file)
            save_response(output_path, response)
    except Exception as e:
        print(f"Error generating {response_file}: {e}")
        response = ""
    
    return response

def refine_story(story, feedback, request, model, prompt, tok, temp, save=False):

    # build judge prompt
    prompt_file = "refine"
    template_path = os.path.join(TEMPLATE_DIR, prompt_file)
    refine_prompt = build_prompt(template_path, feedback=feedback, story_text=story)

    try:
        print(f"Refining story for {request['id']} ({request['category']}) using {model}...")
        print(refine_prompt)
        response = call_model(refine_prompt, tok, temp)
        # print(response)
        print("Story Length : ", len(response.split()) )
        if save:
            response_file = f"{request['id']}_{request['category']}_{prompt}_{model}_{tok}_{temp}_refined.txt"
            output_path = os.path.join(RESPONSE_DIR, response_file)
            save_response(output_path, response)
    except Exception as e:
        print(f"Error generating {response_file}: {e}")
        response = ""
    
    return response

def should_regenerate(judge_data, threshold=5):
    for criterion in ["clarity", "creativity", "appropriateness", "structure", "moral"]:
        if judge_data[criterion]["score"] < threshold:
            return True
    return False

def batch_mode():
    # ------------------------------------- User interface (python main) -------------------------------------
    # Included the flexibility to have multiple models
    models = ["gpt-3.5-turbo"]
    data = load_jsonl(DATA_FILE)
    prompt = "arc"
    tok = 3000
    temp = 0.7
    for request in data:
        for model in models:
            # prompt serves like a version - different versions of prompts
            story = generate_story(request, model, prompt, tok, temp)

            judgment = generate_judge(story, request, model, prompt, tok ,temp)
            judgment_json = parse_judge_response(judgment) # this might fail

            if judgment_json:
                if should_regenerate(judgment_json):

                    refined_story = refine_story(story, judgment_json, request, model, prompt, tok, temp)
                else:
                    print(f"Story {request['id']} meets quality threshold — keeping original.")
            # else:
                # just use original story

                # or can generate again

def main():
    mode = input("Run in interactive or batch mode? (i/b): ").strip().lower()
    if mode == "i":
        os.system("streamlit run app.py")
    else:
        batch_mode()

if __name__ == "__main__":
    main()