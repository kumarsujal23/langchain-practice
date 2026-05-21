from langchain_community.document_loaders import DirectoryLoader, PyPDFLoader

loader = DirectoryLoader(
    path='',# give path of the directory
    glob='*.pdf', # tell the format like for textfiles "**/*.txt" and so on
    loader_cls=PyPDFLoader
)

docs = loader.lazy_load() # when large pdf's then instead of laoding them at once in memory lazy_load() does on demand. 
                          # so use lazy_load() in place of load() when large pdf

for document in docs:
    print(document.metadata)