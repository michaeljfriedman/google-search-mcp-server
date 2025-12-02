'''
Example MCP client. Calls Google Search MCP server.
'''

import asyncio
from fastmcp import Client

SERVER_URL = 'http://0.0.0.0:8000/sse'


# Run client
async def main():
    try:
        client = Client(url=SERVER_URL, transport='sse')
    except Exception as e:
        raise Exception('Could not connect to server:', e)

    async with client:
        try:
            tools = await client.list_tools()
            result = await client.call_tool(
                'search', {'query': 'how to solve a rubiks cube'})
        except Exception as e:
            raise Exception('Server requests failed:', e)

    print('Tools:', tools)
    print('Tool result:', result.data)


if __name__ == '__main__':
    asyncio.run(main())
