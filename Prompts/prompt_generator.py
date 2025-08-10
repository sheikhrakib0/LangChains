from langchain_core.prompts import PromptTemplate

#template
template =   PromptTemplate(
    template = """
Please summarize the research paper titled "{paper_input}" with the following specification:
Explanatin Style: {style_input}
Explanation Length: {length_input}
1. Mathematical Details
2. Analogies
If certain information isn't available in the paper, response with " I don't know".
Ensure the summary is clear and aligned with the paper
""",
input_variables = ['paper_input', 'style_input', 'length_input'],
validate_template = True
)


template.save('template.json')
