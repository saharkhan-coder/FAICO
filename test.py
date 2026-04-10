from openai import OpenAI

# ایجاد یک نمونه از کلاینت با کلید API خود
client = OpenAI(base_url='https://api.gapgpt.app/v1', api_key='sk-j8ajggi8Yw1TnK5ACJOmYvbaTs5YhKVvniq6pJpediICmydN')

response = client.chat.completions.create(
    model="gpt-4o",
    messages=[
        {"role": "user", "content": "سلام!"}
    ]
)

print(response.choices[0].message.content)
