import random

class Fakellm:

    def __init__(self):
        print("llm created")

    def predict(self, prompt):

        response_list = [
            "Dhaka is the capital of Bangladesh.",
            "BPL is a cricket league",
            "AI is far more dangeriuos than we think"
        ]

        return {"response" : random.choice(response_list)}
    
llm = Fakellm()
result = llm.predict("What is the capital city of Bangladesh?")

print(result)


class FakeTemplate:

    def __init__(self, template, input_variables):
        self.template = template
        self.input_variables = input_variables

    def format(self, input_dict):
        return self.template.format(**input_dict)
    
template = FakeTemplate(
    template="Write a {length} of poem about the {topic}",
    input_variables=['topic']
)

prompt = template.format({'length': 'short', 'topic':'Bhutan'})
print(prompt)

result2 = llm.predict(prompt)
print("result from the llm is: ", result2)