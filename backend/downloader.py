import click, json, time, requests
from models import Info

@click.command()
@click.option("--id", required=True)
@click.option("--info", required=True)
def main(info):
    info = Info.from_json(info)

    print(json.dumps({
        "id": id,
        "dwn_speed":
        }), flush=True)

if __name__ == "__main__":
    main()
