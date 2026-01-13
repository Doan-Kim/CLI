import click
from commands.analysis import analyze
from commands.transform import transform

@click.group()
def cli():
    """이미지 해석 및 처리 CLI 도구입니다."""
    pass

# 기능별 커맨드 그룹 추가
cli.add_command(analyze)
cli.add_command(transform)

if __name__ == '__main__':
    cli()