import asyncclick as click

# from zuni.llm.


@click.group
def app():
    pass


@app.command()
def ask() -> None:
    print("This command will ask the llm")
