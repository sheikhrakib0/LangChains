from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain.schema.runnable import RunnableSequence, RunnableParallel, RunnablePassthrough, RunnableLambda
from dotenv import load_dotenv

load_dotenv()

# A simple runnablelambda
def word_counter(text):
    return len(text.split())

runnable_word_counter = RunnableLambda(word_counter)
numberwords = runnable_word_counter.invoke('Hi, how are you?')

# let's build a chain like real one 
model = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0.1)

prompt = PromptTemplate(
    template="Generate a joke about {topic}",
    input_variables=['topic']
)

parser = StrOutputParser()

chain_joke = RunnableSequence(prompt, model, parser)


parellel_chain = RunnableParallel({
    'joke': RunnablePassthrough(),
    'word_count': RunnableLambda(word_counter)
})
# We can also give input as RunnableLambda(lambda x: len(x.split()))


chain = RunnableSequence(chain_joke, parellel_chain)

result = chain.invoke({"topic": "ai"})

print(result)

