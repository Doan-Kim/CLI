import click
import os
from pathlib import Path
import shutil

@click.group()
def io():
    """파일 입출력 관련 명령어 모음"""
    pass

@io.command()
@click.argument('input_path', type=click.Path(exists=True))
@click.argument('output_format', type=click.Choice(['jpg', 'png', 'bmp', 'gif', 'webp', 'tiff']))
@click.option('--output', '-o', type=click.Path(), help='출력 파일 경로 (기본: 같은 이름으로 포맷만 변경)')
@click.option('--quality', type=int, default=95, help='JPG 품질 (1-100, 기본: 95)')
def convert(input_path, output_format, output, quality):
    """이미지 포맷을 변환합니다."""
    click.echo(f"🔄 포맷 변환 중: {output_format.upper()}")
    
    try:
        from PIL import Image
        
        input_path = Path(input_path)
        
        if output:
            output_path = Path(output)
        else:
            output_path = input_path.with_suffix(f'.{output_format}')
        
        with Image.open(input_path) as img:
            # RGB로 변환 (일부 포맷은 RGBA를 지원하지 않음)
            if output_format in ['jpg', 'jpeg'] and img.mode in ['RGBA', 'LA', 'P']:
                rgb_img = Image.new('RGB', img.size, (255, 255, 255))
                rgb_img.paste(img, mask=img.split()[-1] if img.mode == 'RGBA' else None)
                img = rgb_img
            
            save_kwargs = {}
            if output_format in ['jpg', 'jpeg']:
                save_kwargs['quality'] = quality
                save_kwargs['optimize'] = True
            
            img.save(output_path, **save_kwargs)
            
            click.echo(f"✅ 변환 완료: {input_path.suffix} → .{output_format}")
            click.echo(f"💾 저장 완료: {output_path}")
    except Exception as e:
        click.echo(f"❌ 오류 발생: {e}", err=True)

@io.command()
@click.argument('directory', type=click.Path(exists=True))
@click.option('--format', '-f', 'formats', multiple=True, help='검색할 이미지 포맷 (예: jpg, png)')
@click.option('--recursive/--no-recursive', default=False, help='하위 디렉토리 포함 검색')
@click.option('--min-size', type=int, help='최소 파일 크기 (KB)')
@click.option('--max-size', type=int, help='최대 파일 크기 (KB)')
def list(directory, formats, recursive, min_size, max_size):
    """디렉토리의 이미지 파일을 나열합니다."""
    click.echo(f"📁 디렉토리 스캔 중: {directory}")
    
    try:
        directory = Path(directory)
        
        # 검색할 포맷 설정
        if formats:
            search_formats = [f'.{f.lower()}' for f in formats]
        else:
            search_formats = ['.jpg', '.jpeg', '.png', '.bmp', '.gif', '.webp', '.tiff']
        
        # 파일 검색
        files = []
        pattern = '**/*' if recursive else '*'
        
        for ext in search_formats:
            files.extend(directory.glob(f'{pattern}{ext}'))
        
        # 필터링
        filtered_files = []
        for file in files:
            if file.is_file():
                size_kb = file.stat().st_size / 1024
                
                if min_size and size_kb < min_size:
                    continue
                if max_size and size_kb > max_size:
                    continue
                
                filtered_files.append(file)
        
        # 결과 출력
        click.echo(f"\n✅ 총 {len(filtered_files)}개의 이미지 파일 발견:\n")
        
        for file in sorted(filtered_files):
            size_kb = file.stat().st_size / 1024
            rel_path = file.relative_to(directory) if recursive else file.name
            click.echo(f"  📄 {rel_path} ({size_kb:.1f} KB)")
    
    except Exception as e:
        click.echo(f"❌ 오류 발생: {e}", err=True)

@io.command()
@click.argument('source_dir', type=click.Path(exists=True))
@click.argument('dest_dir', type=click.Path())
@click.option('--format', '-f', 'target_format', type=click.Choice(['jpg', 'png', 'webp']), required=True)
@click.option('--quality', type=int, default=85, help='변환 품질 (기본: 85)')
@click.option('--keep-original/--no-keep-original', default=True, help='원본 파일 유지')
def batch_convert(source_dir, dest_dir, target_format, quality, keep_original):
    """디렉토리의 모든 이미지를 일괄 변환합니다."""
    click.echo(f"🔄 일괄 변환 시작: {target_format.upper()}")
    
    try:
        from PIL import Image
        
        source_dir = Path(source_dir)
        dest_dir = Path(dest_dir)
        dest_dir.mkdir(parents=True, exist_ok=True)
        
        # 이미지 파일 찾기
        image_exts = ['.jpg', '.jpeg', '.png', '.bmp', '.gif', '.webp', '.tiff']
        files = [f for f in source_dir.iterdir() if f.suffix.lower() in image_exts]
        
        click.echo(f"📁 {len(files)}개의 파일을 처리합니다...\n")
        
        success_count = 0
        for file in files:
            try:
                output_path = dest_dir / f"{file.stem}.{target_format}"
                
                with Image.open(file) as img:
                    # RGB 변환
                    if target_format in ['jpg', 'jpeg'] and img.mode in ['RGBA', 'LA', 'P']:
                        rgb_img = Image.new('RGB', img.size, (255, 255, 255))
                        rgb_img.paste(img, mask=img.split()[-1] if img.mode == 'RGBA' else None)
                        img = rgb_img
                    
                    save_kwargs = {}
                    if target_format in ['jpg', 'jpeg', 'webp']:
                        save_kwargs['quality'] = quality
                    
                    img.save(output_path, **save_kwargs)
                    success_count += 1
                    click.echo(f"  ✅ {file.name} → {output_path.name}")
            
            except Exception as e:
                click.echo(f"  ❌ {file.name}: {e}")
        
        click.echo(f"\n✅ 완료: {success_count}/{len(files)} 파일 변환됨")
        
    except Exception as e:
        click.echo(f"❌ 오류 발생: {e}", err=True)

@io.command()
@click.argument('source_path', type=click.Path(exists=True))
@click.argument('dest_path', type=click.Path())
@click.option('--move/--copy', default=False, help='이동 또는 복사 (기본: 복사)')
def relocate(source_path, dest_path, move):
    """이미지 파일을 이동하거나 복사합니다."""
    operation = "이동" if move else "복사"
    click.echo(f"📦 파일 {operation} 중...")
    
    try:
        source_path = Path(source_path)
        dest_path = Path(dest_path)
        
        # 대상 디렉토리 생성
        dest_path.parent.mkdir(parents=True, exist_ok=True)
        
        if move:
            shutil.move(str(source_path), str(dest_path))
        else:
            shutil.copy2(str(source_path), str(dest_path))
        
        click.echo(f"✅ {operation} 완료:")
        click.echo(f"  FROM: {source_path}")
        click.echo(f"  TO:   {dest_path}")
    
    except Exception as e:
        click.echo(f"❌ 오류 발생: {e}", err=True)

@io.command()
@click.option('--type', 'select_type', 
              type=click.Choice(['file', 'files', 'folder', 'save']),
              default='file',
              help='선택 유형 (file: 단일 파일, files: 여러 파일, folder: 폴더, save: 저장 위치)')
@click.option('--title', default='파일 선택', help='대화상자 제목')
@click.option('--filetypes', help='파일 형식 필터 (예: "Image files|*.jpg;*.png|All files|*.*")')
def browse(select_type, title, filetypes):
    """파일 탐색기를 열어 파일/폴더 경로를 선택합니다."""
    try:
        import tkinter as tk
        from tkinter import filedialog
        
        # Tkinter 루트 윈도우 생성 (숨김)
        root = tk.Tk()
        root.withdraw()
        root.attributes('-topmost', True)
        
        # 파일 형식 필터 파싱
        file_filter = []
        if filetypes:
            # "Image files|*.jpg;*.png|All files|*.*" 형식 파싱
            parts = filetypes.split('|')
            for i in range(0, len(parts), 2):
                if i + 1 < len(parts):
                    name = parts[i]
                    extensions = parts[i + 1]
                    file_filter.append((name, extensions))
        else:
            # 기본값: 이미지 파일
            if select_type != 'folder':
                file_filter = [
                    ("이미지 파일", "*.jpg *.jpeg *.png *.bmp *.gif *.tiff *.webp"),
                    ("모든 파일", "*.*")
                ]
        
        result = None
        
        if select_type == 'file':
            # 단일 파일 선택
            result = filedialog.askopenfilename(
                title=title,
                filetypes=file_filter if file_filter else [("모든 파일", "*.*")]
            )
        elif select_type == 'files':
            # 여러 파일 선택
            result = filedialog.askopenfilenames(
                title=title,
                filetypes=file_filter if file_filter else [("모든 파일", "*.*")]
            )
        elif select_type == 'folder':
            # 폴더 선택
            result = filedialog.askdirectory(title=title)
        elif select_type == 'save':
            # 저장 위치 선택
            result = filedialog.asksaveasfilename(
                title=title,
                filetypes=file_filter if file_filter else [("모든 파일", "*.*")]
            )
        
        root.destroy()
        
        # 결과 출력
        if result:
            if isinstance(result, tuple):
                # 여러 파일 선택
                click.echo(f"✅ {len(result)}개의 파일이 선택되었습니다:\n")
                for i, path in enumerate(result, 1):
                    click.echo(f"  [{i}] {path}")
            else:
                # 단일 파일/폴더 선택
                click.echo(f"✅ 선택된 경로:")
                click.echo(f"  {result}")
        else:
            click.echo("⚠️  선택이 취소되었습니다.")
            
    except ImportError:
        click.echo(f"❌ Tkinter가 설치되어 있지 않습니다.", err=True)
    except Exception as e:
        click.echo(f"❌ 오류 발생: {e}", err=True)
