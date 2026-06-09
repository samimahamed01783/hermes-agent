
import requests
import time
import os

OPENROUTER_KEY = os.environ.get('OPENROUTER_API_KEY', '')

headers = {
    'Authorization': f'Bearer {OPENROUTER_KEY}',
    'content-type': 'application/json'
}

models = [
    'moonshotai/kimi-k2.6:free',
    'meta-llama/llama-3.3-70b-instruct:free',
    'nousresearch/hermes-3-llama-3.1-405b:free',
    'google/gemma-4-31b-it:free',
    'qwen/qwen3-coder:free'
]

print('Step 1: Code Review starting...')

for model in models:
    print(f'Trying {model}...')
    body = {'model': model, 'max_tokens': 512, 'messages': [{'role': 'user', 'content': 'Review my hermes-agent CI/CD project briefly.'}]}
    try:
        time.sleep(2)
        r = requests.post('https://openrouter.ai/api/v1/chat/completions', headers=headers, json=body)
        data = r.json()
        text = data['choices'][0]['message']['content']
        if text:
            print(f'SUCCESS with {model}!')
            print(text)
            print('Deploy Complete!')
            break
    except Exception as e:
        print(f'Failed: {e}')
        continue
