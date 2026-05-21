from langchain_community.tools import ShellTool
shell_tool = ShellTool()

results = shell_tool.invoke('ls')

print(results)

#Tools are like functions with capability to interact with llm 