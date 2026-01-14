import click
import sys
import shlex
from commands.Image.analysis import analyze
from commands.Image.transform import transform
from commands.IO.file_ops import io

ASCII_LOGO = r"""
╔═══════════════════════════════════════════════════════════╗
║                                                           ║
║   ███████╗██████╗ ██╗ █████╗                              ║
║   ██╔════╝██╔══██╗██║██╔══██╗                             ║
║   ███████╗██║  ██║██║███████║                             ║
║   ╚════██║██║  ██║██║██╔══██║                             ║
║   ███████║██████╔╝██║██║  ██║                             ║
║   ╚══════╝╚═════╝ ╚═╝╚═╝  ╚═╝                             ║
║                                                           ║
║        Single Droplet Image Analyze v1.0.0                ║
║                                                           ║
╚═══════════════════════════════════════════════════════════╝
"""

@click.group()
@click.version_option(version='1.0.0', prog_name='ImageCLI')
def cli():
    """
    🖼️  이미지 해석 및 처리 CLI 도구
    
    DOS 스타일의 명령줄 인터페이스로 이미지 분석, 변환, 파일 관리 등
    다양한 기능을 제공합니다.
    
    사용 가능한 명령어 그룹:
    
      analyze    - 이미지 분석 (OCR, 객체 탐지, 색상 분석 등)
      transform  - 이미지 변환 (크기 조정, 회전, 필터 등)
      io         - 파일 입출력 (포맷 변환, 일괄 처리 등)
    
    각 명령어 그룹의 하위 명령어를 보려면:
      help <그룹>
    
    예시:
      analyze ocr image.jpg
      transform resize input.jpg output.jpg --width 800
      io convert image.png jpg
      
    종료하려면: exit 또는 quit
    """
    pass

@cli.command()
def logo():
    """ASCII 로고를 표시합니다."""
    click.echo(ASCII_LOGO)

@cli.command()
def info():
    """프로그램 정보를 표시합니다."""
    click.echo(ASCII_LOGO)
    click.echo("📌 프로그램 정보:")
    click.echo("  - 버전: 1.0.0")
    click.echo("  - 개발: Image CLI Team")
    click.echo("  - 설명: DOS 스타일 이미지 해석 및 처리 도구")
    click.echo("\n📚 주요 기능:")
    click.echo("  ✓ OCR (텍스트 추출)")
    click.echo("  ✓ 객체 탐지")
    click.echo("  ✓ 색상 분석")
    click.echo("  ✓ 이미지 변환 (크기 조정, 회전, 자르기)")
    click.echo("  ✓ 필터 적용")
    click.echo("  ✓ 포맷 변환 및 일괄 처리")
    click.echo("\n💡 도움말: help")

@cli.command()
def clear():
    """화면을 지웁니다."""
    import os
    os.system('cls' if os.name == 'nt' else 'clear')

# 기능별 커맨드 그룹 추가
cli.add_command(analyze)
cli.add_command(transform)
cli.add_command(io)

def interactive_shell():
    """대화형 셸 모드"""
    click.echo(ASCII_LOGO)
    click.echo("🎯 대화형 모드로 시작합니다. 'help'를 입력하면 도움말을 볼 수 있습니다.")
    click.echo("종료하려면 'exit' 또는 'quit'를 입력하세요.\n")
    
    while True:
        try:
            # 프롬프트 표시
            command_input = input("ImgCLI> ").strip()
            
            # 빈 입력은 무시
            if not command_input:
                continue
            
            # 종료 명령어
            if command_input.lower() in ['exit', 'quit', 'q']:
                click.echo("👋 프로그램을 종료합니다.")
                break
            
            # help 명령어 처리
            if command_input.lower() == 'help':
                command_input = '--help'
            
            # clear 명령어 처리
            if command_input.lower() in ['clear', 'cls']:
                import os
                os.system('cls' if os.name == 'nt' else 'clear')
                continue
            
            # 명령어 파싱 (공백과 따옴표 처리)
            try:
                args = shlex.split(command_input)
            except ValueError as e:
                click.echo(f"❌ 명령어 파싱 오류: {e}")
                continue
            
            # Click CLI 실행
            try:
                cli(args, standalone_mode=False)
            except SystemExit:
                # --help 등으로 인한 정상 종료는 무시
                pass
            except click.ClickException as e:
                e.show()
            except Exception as e:
                click.echo(f"❌ 오류 발생: {e}")
            
            # 명령어 실행 후 빈 줄
            click.echo()
            
        except KeyboardInterrupt:
            click.echo("\n\n👋 프로그램을 종료합니다.")
            break
        except EOFError:
            click.echo("\n\n👋 프로그램을 종료합니다.")
            break

if __name__ == '__main__':
    # 인수가 있으면 일반 모드, 없으면 대화형 모드
    if len(sys.argv) > 1:
        cli()
    else:
        interactive_shell()