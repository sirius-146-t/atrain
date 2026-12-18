import asyncio
import time


async def call_llm(name: str, seconds: int):
    print(f"开始调用 {name}...")
    await asyncio.sleep(seconds)
    print(f"{name} 完成")
    return f"{name}的结果"


async def main():
    start = time.time()

    results = await asyncio.gather(
        call_llm("模型A", 2),
        call_llm("模型B", 2),
        call_llm("模型C", 2),
    )

    print("全部结果:", results)
    print("总耗时:", round(time.time() - start, 2), "秒")


if __name__ == "__main__":
    asyncio.run(main())
