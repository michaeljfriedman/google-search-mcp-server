'''
Example MCP server. Supports calling Google Custom Search API.
'''

import json
import os
from fastmcp import FastMCP
from googleapiclient.discovery import build

# Set API keys
GOOGLE_CUSTOM_SEARCH_API_KEY = os.environ.get('GOOGLE_CUSTOM_SEARCH_API_KEY')
GOOGLE_PROGRAMMABLE_SEARCH_ENGINE_ID = os.environ.get('GOOGLE_PROGRAMMABLE_SEARCH_ENGINE_ID')

# Initialize MCP
mcp = FastMCP('Example MCP server. Supports calling Google Custom Search API.')

@mcp.tool
async def search(query: str) -> dict[str, list]:
    '''
    Calls Google Custom Search API given a query string, and returns a list
    of the urls & snippets from the API response

    Args:
    - query: Input query string

    Returns:
    - dict with the following format (items will be empty if no results):
        {
            'items': [
                {
                    'link': 'http://...',
                    'snippet': 'This is a short description of the link'
                },
                ...
            ]
        }
    '''
    api = 'customsearch'
    version = 'v1'
    response = {'items': []}

    # Call API
    try:
        service = build(api, version, developerKey=GOOGLE_CUSTOM_SEARCH_API_KEY)
        google_response = service.cse().list(
            q=query,
            cx=GOOGLE_PROGRAMMABLE_SEARCH_ENGINE_ID,
        ).execute()
    except Exception as e:
        print('Google Search API call failed:', e)
        return response

    # Extract links & snippets from response
    if google_response and 'items' in google_response and google_response.items:
        try:
            response['items'] = [
                {
                    'link': item['link'],
                    'snippet': item['snippet']
                }
                for item in google_response['items'] if 'link' in item and 'snippet' in item
            ]
        except TypeError as e:
            print('Google Search API items in response is could not be iterated:', e)
            return response
    else:
        print('Google Search API response has invalid format:', json.dumps(google_response))

    return response


def main():
    '''
    Runs server
    '''
    # Check for API key
    if not GOOGLE_CUSTOM_SEARCH_API_KEY:
        raise Exception('Google Custom Search API key not provided. Please set environment variable GOOGLE_CUSTOM_SEARCH_API_KEY with your API key.')

    if not GOOGLE_PROGRAMMABLE_SEARCH_ENGINE_ID:
        raise Exception('Google Programmable Search Engine ID not provided. Please set environment variable GOOGLE_PROGRAMMABLE_SEARCH_ENGINE_ID with your Search Engine ID.')

    # Start server
    port = 8000
    print('Starting MCP server on port {port}'.format(port=port))
    try:
        mcp.run(transport='http', port=port)
    except KeyboardInterrupt:
        raise Exception('Server stopped by user')
    except Exception as e:
        raise Exception('Server error:', e)

if __name__ == '__main__':
    main()
