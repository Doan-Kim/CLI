import click

@click.group()
def analyze():
    """이미지 분석 관련 명령어 모음"""
    pass

@analyze.command()
@click.argument('path')
def text(path):
    """이미지에서 텍스트를 추출합니다 (OCR)."""
    click.echo(f"{path} 경로의 이미지를 해석 중...")
    # 여기에 실제 이미지 해석 로직 추가