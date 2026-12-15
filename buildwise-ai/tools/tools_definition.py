"""
BuildWise AI - Tool Definitions

This file describes the tools that Claude is allowed to use.

Important:
1. These are tool descriptions, not implementations.
2. Claude reads these definitions to understand available tools.
3. Python will execute the actual functions in a later exercise.
"""

BUILDWISE_TOOLS = [

    {
        "name": "equipment_lookup",

        "description": (
            "Retrieve engineering information about an equipment item "
            "from the Orion Industrial Complex (OIC) project dataset. "
            "Use this when the user asks about an equipment tag, "
            "equipment specifications, or equipment details."
        ),

        "input_schema": {
            "type": "object",

            "properties": {
                "equipment_tag": {
                    "type": "string",
                    "description": (
                        "The equipment tag, for example P-204, "
                        "V-118, or ST-033."
                    )
                }
            },

            "required": ["equipment_tag"]
        }
    },

    {
        "name": "technical_query_lookup",

        "description": (
            "Retrieve the status and available details of a technical "
            "query (TQ) from the OIC Technical Query Register. "
            "Use this when the user asks about a technical query, "
            "its status, or its resolution."
        ),

        "input_schema": {
            "type": "object",

            "properties": {
                "query_id": {
                    "type": "string",
                    "description": (
                        "The technical query identifier."
                    )
                }
            },

            "required": ["query_id"]
        }
    },

    {
        "name": "document_search",

        "description": (
            "Search the available OIC engineering documents for "
            "information relevant to a user's question. "
            "Use this when the answer requires searching project "
            "specifications, datasheets, schedules, or guidelines."
        ),

        "input_schema": {
            "type": "object",

            "properties": {
                "search_query": {
                    "type": "string",
                    "description": (
                        "The engineering topic, equipment tag, "
                        "or information to search for."
                    )
                }
            },

            "required": ["search_query"]
        }
    }

]