from mcp.server.fastmcp import FastMCP
from pydantic import BaseModel, Field

class ArithmeticInput(BaseModel):
    a: float = Field(..., description="The first number")
    b: float = Field(..., description="The second number")

class ArithmeticOutput(BaseModel):
    result: float = Field(..., description="The result of the arithmetic operation")
    expression: str = Field(..., description="The expression evaluated")

mcp = FastMCP(
    "arithmetic_server",
    host="localhost",
    port=3000,
    stateless_http=True
)

@mcp.tool("add_numbers")
async def add_numbers(input: ArithmeticInput) -> ArithmeticOutput:
    """
    Add two numbers and return the result.

    Args:
        input (ArithmeticInput): The input to the add_numbers tool.

    Returns:
        ArithmeticOutput: The output of the add_numbers tool.
    """
    result=input.a + input.b
    expression=f"{input.a} + {input.b} = {result}"
    return ArithmeticOutput(result=result, expression=expression)

if __name__ == "__main__":
    mcp.run(transport="streamable-http")
