import random
from abc import ABC, abstractmethod

class Runnable(ABC):

    #abstractmethod
    def invoke(input_data):
        pass


class Fakellm(Runnable):

    def __init__(self):
        print("llm created")

    def invoke(self, prompt):
        response_list = [
            "Dhaka is the capital of Bangladesh.",
            "BPL is a cricket league",
            "AI is far more dangeriuos than we think"
        ]

        return {"response" : random.choice(response_list)}
    
    #will be depricated in future
    def predict(self, prompt):

        response_list = [
            "Dhaka is the capital of Bangladesh.",
            "BPL is a cricket league",
            "AI is far more dangeriuos than we think"
        ]

        return {"response" : random.choice(response_list)}
    
llm = Fakellm()


class FakeTemplate(Runnable):

    def __init__(self, template, input_variables):
        self.template = template
        self.input_variables = input_variables

    def invoke(self, input_dict):
        return self.template.format(**input_dict)

    # will be depricated in future
    def format(self, input_dict):
        return self.template.format(**input_dict)
    
class FakeOutputParser(Runnable):

    def __init__(self):
        pass
    def invoke(self, input_data):
        return input_data["response"]
    

class RunnableConnector(Runnable):
    
    def __init__(self, runnable_list):
        self.runnable_list = runnable_list

    def invoke(self, input_data):
        
        for runnable in self.runnable_list:
            input_data = runnable.invoke(input_data)

        return input_data


template = FakeTemplate(
    template="Write a {length} of poem about the {topic}",
    input_variables=['topic']
)

parser = FakeOutputParser()

prompt = template.format({'length': 'short', 'topic':'Bhutan'})

# creating chain
chain = RunnableConnector([template, llm, parser])

result = chain.invoke({'length': 'short', 'topic':'Bhutan'})

print(result)



