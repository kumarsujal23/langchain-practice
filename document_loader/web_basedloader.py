from langchain_huggingface import ChatHuggingFace,HuggingFaceEndpoint
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_community.document_loaders import WebBaseLoader
from dotenv import load_dotenv

load_dotenv()

llm=HuggingFaceEndpoint(repo_id="Qwen/Qwen3-Coder-Next",task="text-generation")
model=ChatHuggingFace(llm=llm)
prompt = PromptTemplate(
    template='Answer the following question \n {question} from the following text - \n {text}',
    input_variables=['question','text']
)
parser=StrOutputParser()
url ='https://www.amazon.in/gp/aw/d/B0D5D945Q4/?_encoding=UTF8&pd_rd_plhdr=t&aaxitk=e30a22f4dcb0218d88e00b3b5c3c2c94&hsa_cr_id=0&qid=1778138512&sr=1-1-e0fa1fdd-d857-4087-adda-5bd576b25987&aref=7XGP4hljao&ref_=sbx_s_sparkle_sbtcd_asin_0_rating&pd_rd_w=rTvHx&content-id=amzn1.sym.9269eab1-ae85-443b-9ec2-b2fa4ebaad05%3Aamzn1.sym.9269eab1-ae85-443b-9ec2-b2fa4ebaad05&pf_rd_p=9269eab1-ae85-443b-9ec2-b2fa4ebaad05&pf_rd_r=XW1BTYV34DZQYDR8VDNE&pd_rd_wg=Ot28r&pd_rd_r=a6147454-83cc-4793-8b13-ac81db5aba15&th=1'
loader=WebBaseLoader(url)
docs=loader.load()
chain = prompt | model | parser
print(chain.invoke({'question':'What is the prodcut that we are talking about?', 'text':docs[0].page_content}))