import sys
from pathlib import Path
from typing import Optional
import typer
from scrappy import api_client, config

app = typer.Typer(help="Scrappy - Minimal CLI text sharing tool")


@app.command("set-url")
def set_url(url: str = typer.Argument(..., help="Backend server target URL")):
    """Set the API server endpoint URL."""
    config.set_server_url(url)
    typer.echo(f"Server URL set to: {url}")


@app.command()
def post(
    data: Optional[str] = typer.Argument(None, help="Text to post"),
    custom_id: Optional[str] = typer.Option(
        None, "--id", "-i", help="Custom paste identifier"
    ),
    file: Optional[Path] = typer.Option(
        None, "--file", "-f", help="Path to file to upload"
    ),
    overwrite: bool = typer.Option(
        False, "--overwrite", help="Force overwrite if ID exists"
    ),
):
    """Post text, file content, or piped input to the pastebin."""
    content = ""

    # 1. Check if user passed a file flag
    if file:
        if not file.exists():
            typer.secho(
                f"Error: File '{file}' does not exist.", fg=typer.colors.RED, err=True
            )
            raise typer.Exit(code=1)
        content = file.read_text(encoding="utf-8")
    # 2. Check if user passed text directly as an argument
    elif data:
        content = data
    # 3. Check if input is being piped (e.g., echo "test" | scrappy post)
    elif not sys.stdin.isatty():
        content = sys.stdin.read()

    if not content.strip():
        typer.secho(
            "Error: No content provided to post.", fg=typer.colors.RED, err=True
        )
        raise typer.Exit(code=1)

    try:
        result_url = api_client.create_paste(
            content=content, custom_id=custom_id, overwrite=overwrite
        )
        typer.echo(result_url)
    except Exception as e:
        typer.secho(f"Error: {e}", fg=typer.colors.RED, err=True)
        raise typer.Exit(code=1)


@app.command()
def get(slug: str = typer.Argument(..., help="Identifier of the snippet")):
    """Retrieve raw snippet content."""
    try:
        content = api_client.fetch_paste(slug)
        typer.echo(content, nl=False)
    except Exception as e:
        typer.secho(f"Error: {e}", fg=typer.colors.RED, err=True)
        raise typer.Exit(code=1)


@app.command()
def delete(slug: str = typer.Argument(..., help="Identifier of the snippet")):
    """Delete a snippet."""
    try:
        msg = api_client.remove_paste(slug)
        typer.echo(msg)
    except Exception as e:
        typer.secho(f"Error: {e}", fg=typer.colors.RED, err=True)
        raise typer.Exit(code=1)


if __name__ == "__main__":
    app()
