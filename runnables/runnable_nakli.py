from abc import ABC, abstractmethod
import random

class NakliRunnable(ABC):
    @abstractmethod
    def invoke(intput):
        pass

class Naklillm(NakliRunnable):
    def __init__(self):
        print("llm created")

    def invoke(self,prompt):
        response_list = [
        'Delhi is the capital of India',
        'IPL is a cricket league',
        'AI stands for Artificial Intelligence'
    ]
        return {'response':random.choice(response_list)} 

class NakliPrompt(NakliRunnable):
    def __init__(self,template,in_var):
        self.template=template
        self.in_var=in_var
    def invoke(self,in_dict):
        return self.template.format(**in_dict)    
    
class NakliStrOutputParser(NakliRunnable):
  def __init__(self):
    pass

  def invoke(self, input_data):
    return input_data['response']    
  
class RunnableConnector(NakliRunnable):
   
   def __init__(self,run_list):
      self.run_list=run_list

   def invoke(self,in_data):

      for r in self.run_list:
         in_data=r.invoke(in_data)
      return in_data      

template = NakliPrompt(
    template='Write a {length} poem about {topic}',
    in_var=['length', 'topic']
)  
llm = Naklillm()    
parser = NakliStrOutputParser()
chain = RunnableConnector([template, llm, parser])
print(chain.invoke({'length':'long', 'topic':'india'}))
      