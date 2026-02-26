from mcp.client.streamable_http import streamable_http_client
from mcp import ClientSession
import httpx

import urllib.parse

REGION = "us-east-2"
ACCOUNT_ID = "766932390969"
CW_TOOL_MCP_ARN = f"arn:aws:bedrock-agentcore:{REGION}:{ACCOUNT_ID}:runtime/hosted_tool_qk37x-QaxoH3Ds6h"
TOKEN = "eyJraWQiOiJuSDYyWFwvMEMwQ2lxbmpQSlVIYzVQeDVTaDZqa1lPZnpVbGIxZnNkdUQ3bz0iLCJhbGciOiJSUzI1NiJ9.eyJzdWIiOiIwMThiYzUyMC1jMDExLTcwYmUtYjIwZS0xMWQyNDhkZWJjZWMiLCJpc3MiOiJodHRwczpcL1wvY29nbml0by1pZHAudXMtZWFzdC0yLmFtYXpvbmF3cy5jb21cL3VzLWVhc3QtMl9FeFd1U3k0TWEiLCJjbGllbnRfaWQiOiI2Z204YTcwbnN1bmV2anRoc2Fzb29xamczbCIsIm9yaWdpbl9qdGkiOiI5ZmU2ZjM2NS05NGE3LTRkMzctYTBiMi04Yjg3Mjc4MTFiNGMiLCJldmVudF9pZCI6Ijc5NmQ1ZWU5LWQyMDItNDRiZi1iNzk4LTNlNGQ0YmMwNmZmZSIsInRva2VuX3VzZSI6ImFjY2VzcyIsInNjb3BlIjoiYXdzLmNvZ25pdG8uc2lnbmluLnVzZXIuYWRtaW4iLCJhdXRoX3RpbWUiOjE3NzA2OTQ5MzYsImV4cCI6MTc3MDY5ODUzNiwiaWF0IjoxNzcwNjk0OTM2LCJqdGkiOiJjMzQwMzMxZi0zYTMyLTQ2YjMtOTRmMi1lYjBlNmUwODgxNTkiLCJ1c2VybmFtZSI6Im9wdGltaXplci1hZ2VudC1hZG1pbiJ9.hRgUu9om2buzSuSvP39MTsklTEX7mHbM8AQ93NDaZJIUR3JerqJbZB1-Tr1i-t5if9Bn0YGBpRWd_Czt5FrKInujdOExwTpAP-uk148C7fCJSmYRhNmEzftbIuuTLEBdd98tLouvoL7SZxBHtbmPCENBYUr7U3DD7WNFyoPPcRZpHiSHLY1UHiOThK-4eu6uK3E0G4yzYixZI6v9zF6D8vSq8CXS1vKhKENoPxAF-cCci9tcnY8R928Iz6wStMzqmMZihByCK97Hci0SVBUhmXxBvNr-zYujinPjzRPQ6r3LUmOQs5Lllsle2ZdyGTOdYfA1bwUCOt2FvCJPIIHRoA"
async def main():
    url = f"https://bedrock-agentcore.{REGION}.amazonaws.com/runtimes/{urllib.parse.quote(CW_TOOL_MCP_ARN, safe='')}/invocations?qualifier=DEFAULT"
    headers = {
        "Authorization": f"Bearer {TOKEN}"
    }
    # Connect to a streamable HTTP server
    async with httpx.AsyncClient(headers=headers) as client:
        async with streamable_http_client(url, http_client=client) as (
            read_stream,
            write_stream,
            _,
        ):
        # Create a session using the client streams
            async with ClientSession(read_stream, write_stream) as session:
                # Initialize the connection
                await session.initialize()
                # Call a tool
                result = await session.call_tool("get_metric_data", arguments={"namespace": "AWS/EC2", "metric_name": "CPUUtilization", "start_time": "2023-01-01T00:00:00Z", "end_time": "2023-01-01T01:00:00Z"})
                print("Result:", result)
                # tools_response = await session.list_tools()
                # print("Available tools:", tools_response)

            
if __name__ == "__main__":
    import asyncio
    asyncio.run(main())