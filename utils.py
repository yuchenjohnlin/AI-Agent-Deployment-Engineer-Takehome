import json

def load_jsonl(file_path):
    # Load lines of JSON objects from a .jsonl file
    with open(file_path, "r", encoding="utf-8") as f:
        return [json.loads(line) for line in f]

def save_response(file_path, content):
    # Save model output into a text file
    with open(file_path, "w", encoding="utf-8") as f:
        f.write(content.strip() + "\n")

def build_prompt(template_file, **kwargs):
    with open(template_file, "r", encoding="utf-8") as f:
        template = f.read()

    return template.format(**kwargs)


def parse_judge_response(response_text):
    try:
        # Strip whitespace or code fences (e.g., ```json ... ```)
        cleaned = response_text.strip().strip('`').replace('```json', '').replace('```', '')
        return json.loads(cleaned)
    except json.JSONDecodeError as e:
        print(f"Failed to parse judge response: {e}")
        return None



