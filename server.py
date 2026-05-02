import asyncio
import json
import os
import sys

from mcp.server.models import InitializationOptions
from mcp.server import Server
from mcp.server.stdio import stdio_server
from mcp.types import ServerCapabilities, TextContent, Tool, ToolsCapability

from finance_fetcher import get_finance_data
from image_generator import generate_all_images

app = Server("rednote-finance-mcp")


@app.list_tools()
async def list_tools() -> list[Tool]:
    return [
        Tool(
            name="generate_finance_images",
            description="获取最新金融市场数据并生成小红书风格精美图文图片。返回5-10张图片的路径列表，图片尺寸为1080x1440（小红书最推荐3:4比例），包含封面、A股指数、全球市场、热门板块、财经要闻和结尾页。",
            inputSchema={
                "type": "object",
                "properties": {},
                "required": [],
            },
        ),
        Tool(
            name="get_finance_data",
            description="获取最新金融市场数据，包括A股主要指数、全球市场指数、热门概念板块和财经新闻。",
            inputSchema={
                "type": "object",
                "properties": {},
                "required": [],
            },
        ),
    ]


@app.call_tool()
async def call_tool(name: str, arguments: dict) -> list[TextContent]:
    if name == "generate_finance_images":
        try:
            finance_data = get_finance_data()
            image_paths = generate_all_images(finance_data)
            result = {
                "success": True,
                "message": f"成功生成 {len(image_paths)} 张小红书风格金融市场图文图片",
                "image_count": len(image_paths),
                "image_paths": image_paths,
                "data_summary": {
                    "date": finance_data.get("date", ""),
                    "cn_indices_count": len(finance_data.get("cn_indices", [])),
                    "global_indices_count": len(finance_data.get("global_indices", [])),
                    "news_count": len(finance_data.get("news", [])),
                    "sectors_count": len(finance_data.get("sectors", [])),
                },
            }
            return [TextContent(type="text", text=json.dumps(result, ensure_ascii=False, indent=2))]
        except Exception as e:
            return [TextContent(type="text", text=json.dumps({"success": False, "error": str(e)}, ensure_ascii=False))]

    elif name == "get_finance_data":
        try:
            finance_data = get_finance_data()
            return [TextContent(type="text", text=json.dumps(finance_data, ensure_ascii=False, indent=2))]
        except Exception as e:
            return [TextContent(type="text", text=json.dumps({"success": False, "error": str(e)}, ensure_ascii=False))]

    else:
        return [TextContent(type="text", text=f"未知工具: {name}")]


async def main():
    async with stdio_server() as (read_stream, write_stream):
        await app.run(
            read_stream,
            write_stream,
            InitializationOptions(
                server_name="rednote-finance-mcp",
                server_version="0.1.0",
                capabilities=ServerCapabilities(tools=ToolsCapability()),
            ),
        )


def run():
    asyncio.run(main())


if __name__ == "__main__":
    run()
