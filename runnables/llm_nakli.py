import random

class Naklillm:
    def __init__(self):
        print("llm created")

    def predict(self,prompt):
        response_list = [
        'Delhi is the capital of India',
        'IPL is a cricket league',
        'AI stands for Artificial Intelligence'
    ]
        return {'response':random.choice(response_list)}   
    
class NakliPrompt:
    def __init__(self,template,in_var):
        self.template=template
        self.in_var=in_var
    def format(self,in_dict):
        return self.template.format(**in_dict)
    
template = NakliPrompt(
    template='Write a {length} poem about {topic}',
    in_var=['length', 'topic']
)
prompt = template.format({'length':'short','topic':'india'})
llm = Naklillm()
print(prompt)
print(llm.predict(prompt))


