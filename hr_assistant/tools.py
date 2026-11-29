from langchain.tools import tool

def create_search_tool(retriever):
    """Return a @tool function that searches the HR policy document"""

    @tool
    def search_hr_policy(question: str) -> str:
        """Search the Nexon HR policy documents for the specific information requested by the employee.

        Retrieve only the policy passages that directly answer the employee's question.

        For example:
        - For annual leave questions, retrieve annual leave entitlement and its applicable conditions only.
        - For probation questions, retrieve probation-related clauses only.
        - For work-from-home questions, retrieve remote-work policy clauses only.

        Do not return unrelated policies or additional leave categories.

        Return the exact relevant policy text with its section reference when available.

        If no relevant information is found, return: "No relevant policy information found."""

        matching_chunks = retriever.invoke(question)
        return "\n\n".join(chunk.page_content for chunk in matching_chunks)
    
    return search_hr_policy