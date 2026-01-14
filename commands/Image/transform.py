import click
from pathlib import Path

@click.group()
def transform():
    """이미지 변환 관련 명령어 모음"""
    pass

@transform.command()
@click.argument('input_path', type=click.Path(exists=True))
@click.argument('output_path', type=click.Path())
@click.option('--width', type=int, help='새로운 너비')
@click.option('--height', type=int, help='새로운 높이')
@click.option('--scale', type=float, help='비율로 크기 조정 (예: 0.5 = 50%)')
@click.option('--keep-ratio/--no-keep-ratio', default=True, help='가로세로 비율 유지')
def resize(input_path, output_path, width, height, scale, keep_ratio):
    """이미지 크기를 조정합니다."""
    click.echo(f"📐 크기 조정 중: {input_path}")
    
    try:
        from PIL import Image
        
        with Image.open(input_path) as img:
            original_size = img.size
            
            if scale:
                new_size = (int(original_size[0] * scale), int(original_size[1] * scale))
            elif width and height:
                new_size = (width, height)
            elif width:
                ratio = width / original_size[0]
                new_size = (width, int(original_size[1] * ratio) if keep_ratio else original_size[1])
            elif height:
                ratio = height / original_size[1]
                new_size = (int(original_size[0] * ratio) if keep_ratio else original_size[0], height)
            else:
                click.echo("❌ width, height 또는 scale 중 하나를 지정해야 합니다.", err=True)
                return
            
            resized = img.resize(new_size, Image.Resampling.LANCZOS)
            resized.save(output_path)
            
            click.echo(f"✅ {original_size} → {new_size}")
            click.echo(f"💾 저장 완료: {output_path}")
    except Exception as e:
        click.echo(f"❌ 오류 발생: {e}", err=True)

@transform.command()
@click.argument('input_path', type=click.Path(exists=True))
@click.argument('output_path', type=click.Path())
@click.option('--angle', type=float, default=90, help='회전 각도 (기본: 90도)')
@click.option('--expand/--no-expand', default=True, help='이미지 크기 자동 확장')
def rotate(input_path, output_path, angle, expand):
    """이미지를 회전합니다."""
    click.echo(f"🔄 회전 중: {input_path} ({angle}도)")
    
    try:
        from PIL import Image
        
        with Image.open(input_path) as img:
            rotated = img.rotate(angle, expand=expand)
            rotated.save(output_path)
            
            click.echo(f"✅ 회전 완료")
            click.echo(f"💾 저장 완료: {output_path}")
    except Exception as e:
        click.echo(f"❌ 오류 발생: {e}", err=True)

@transform.command()
@click.argument('input_path', type=click.Path(exists=True))
@click.argument('output_path', type=click.Path())
@click.option('--left', type=int, required=True, help='좌측 시작점')
@click.option('--top', type=int, required=True, help='상단 시작점')
@click.option('--right', type=int, required=True, help='우측 끝점')
@click.option('--bottom', type=int, required=True, help='하단 끝점')
def crop(input_path, output_path, left, top, right, bottom):
    """이미지를 자릅니다."""
    click.echo(f"✂️  자르기: {input_path}")
    click.echo(f"📍 영역: ({left}, {top}) → ({right}, {bottom})")
    
    try:
        from PIL import Image
        
        with Image.open(input_path) as img:
            cropped = img.crop((left, top, right, bottom))
            cropped.save(output_path)
            
            click.echo(f"✅ 자르기 완료")
            click.echo(f"💾 저장 완료: {output_path}")
    except Exception as e:
        click.echo(f"❌ 오류 발생: {e}", err=True)

@transform.command()
@click.argument('input_path', type=click.Path(exists=True))
@click.argument('output_path', type=click.Path())
@click.option('--filter', 
              type=click.Choice(['blur', 'sharpen', 'edge', 'emboss', 'grayscale', 'sepia']),
              required=True,
              help='적용할 필터')
@click.option('--intensity', type=float, default=1.0, help='필터 강도 (0.0-2.0)')
def filter(input_path, output_path, filter, intensity):
    """이미지에 필터를 적용합니다."""
    click.echo(f"🎨 필터 적용 중: {filter}")
    
    try:
        from PIL import Image, ImageFilter, ImageEnhance
        
        with Image.open(input_path) as img:
            result = img
            
            if filter == 'blur':
                result = img.filter(ImageFilter.GaussianBlur(radius=intensity * 2))
            elif filter == 'sharpen':
                result = img.filter(ImageFilter.SHARPEN)
                enhancer = ImageEnhance.Sharpness(result)
                result = enhancer.enhance(intensity)
            elif filter == 'edge':
                result = img.filter(ImageFilter.FIND_EDGES)
            elif filter == 'emboss':
                result = img.filter(ImageFilter.EMBOSS)
            elif filter == 'grayscale':
                result = img.convert('L')
            elif filter == 'sepia':
                result = img.convert('RGB')
                # TODO: Sepia 필터 구현
            
            result.save(output_path)
            click.echo(f"✅ 필터 적용 완료")
            click.echo(f"💾 저장 완료: {output_path}")
    except Exception as e:
        click.echo(f"❌ 오류 발생: {e}", err=True)

@transform.command()
@click.argument('input_path', type=click.Path(exists=True))
@click.argument('output_path', type=click.Path())
@click.option('--direction', 
              type=click.Choice(['horizontal', 'vertical', 'both']),
              default='horizontal',
              help='뒤집기 방향')
def flip(input_path, output_path, direction):
    """이미지를 뒤집습니다."""
    click.echo(f"🔃 뒤집기: {direction}")
    
    try:
        from PIL import Image
        
        with Image.open(input_path) as img:
            if direction == 'horizontal':
                result = img.transpose(Image.FLIP_LEFT_RIGHT)
            elif direction == 'vertical':
                result = img.transpose(Image.FLIP_TOP_BOTTOM)
            elif direction == 'both':
                result = img.transpose(Image.FLIP_LEFT_RIGHT).transpose(Image.FLIP_TOP_BOTTOM)
            
            result.save(output_path)
            click.echo(f"✅ 뒤집기 완료")
            click.echo(f"💾 저장 완료: {output_path}")
    except Exception as e:
        click.echo(f"❌ 오류 발생: {e}", err=True)

@transform.command()
@click.argument('input_path', type=click.Path(exists=True))
@click.option('--output', '-o', 'output_path', type=click.Path(), help='출력 파일 경로 (없으면 화면에만 표시)')
@click.option('--normalize/--no-normalize', default=True, help='자동 밝기 정규화')
def tiff_to_png(input_path, output_path, normalize):
    """12비트 TIFF 이미지를 8비트 PNG로 변환합니다."""
    click.echo(f"🔄 TIFF → PNG 변환 중: {input_path}")
    
    try:
        import cv2
        import numpy as np
        
        # 12비트 TIFF 이미지 읽기 (unchanged 플래그로 원본 비트 깊이 유지)
        img = cv2.imread(input_path, cv2.IMREAD_UNCHANGED)
        
        if img is None:
            click.echo(f"❌ 이미지를 읽을 수 없습니다: {input_path}", err=True)
            return
        
        click.echo(f"📊 원본 이미지 정보:")
        click.echo(f"  - 크기: {img.shape[1]} x {img.shape[0]}")
        click.echo(f"  - 데이터 타입: {img.dtype}")
        click.echo(f"  - 채널: {img.shape[2] if len(img.shape) == 3 else 1}")
        
        # 12비트에서 8비트로 변환
        if img.dtype == np.uint16:
            if normalize:
                # 자동 정규화: 실제 min/max 값을 기준으로 0-255로 매핑
                min_val = np.min(img)
                max_val = np.max(img)
                click.echo(f"  - 값 범위: {min_val} ~ {max_val}")
                
                if max_val > min_val:
                    img_normalized = ((img - min_val) / (max_val - min_val) * 255).astype(np.uint8)
                else:
                    img_normalized = np.zeros_like(img, dtype=np.uint8)
                
                click.echo(f"✅ 자동 정규화 적용 (밝기 최적화)")
            else:
                # 단순 비트 시프트: 12비트(0-4095) → 8비트(0-255)
                # 상위 8비트만 사용
                img_normalized = (img >> 4).astype(np.uint8)
                click.echo(f"✅ 비트 시프트 변환 (상위 8비트)")
        else:
            # 이미 8비트이거나 다른 형식인 경우
            img_normalized = img.astype(np.uint8) if img.dtype != np.uint8 else img
            click.echo(f"⚠️  이미지가 이미 8비트이거나 다른 형식입니다.")
        
        # PNG로 저장 또는 화면 표시
        if output_path:
            # 출력 경로가 지정된 경우 저장
            success = cv2.imwrite(output_path, img_normalized)
            
            if success:
                click.echo(f"✅ 변환 완료: 8비트 PNG")
                click.echo(f"💾 저장 완료: {output_path}")
            else:
                click.echo(f"❌ 이미지 저장 실패", err=True)
        else:
            # 출력 경로가 없으면 화면에만 표시
            click.echo(f"🖼️  이미지 표시 중... (아무 키나 눌러 닫기)")
            cv2.imshow('Converted Image (8-bit) - Press any key to close', img_normalized)
            cv2.waitKey(0)
            cv2.destroyAllWindows()
            click.echo(f"✅ 변환 완료: 8비트로 변환됨 (저장 안 함)")
            
    except ImportError:
        click.echo(f"❌ OpenCV가 설치되어 있지 않습니다. 'pip install opencv-python'을 실행하세요.", err=True)
    except Exception as e:
        click.echo(f"❌ 오류 발생: {e}", err=True)