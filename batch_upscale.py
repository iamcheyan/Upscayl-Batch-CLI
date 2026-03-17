import os
import subprocess
import sys

# Paths for Upscayl's bundled engine and models
UPSCAYL_BIN = "/Applications/Upscayl.app/Contents/Resources/bin/upscayl-bin"
UPSCAYL_MODELS = "/Applications/Upscayl.app/Contents/Resources/models"

def batch_upscale(input_dir, model_name="upscayl-standard-4x"):
    # Create output directory
    output_dir = os.path.join(input_dir, "upscaled_results")
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
        print(f"创建输出目录: {output_dir}")

    # Supported image extensions
    valid_extensions = ('.png', '.jpg', '.jpeg', '.webp', '.bmp', '.tga')
    
    # List all files
    files = [f for f in os.listdir(input_dir) if f.lower().endswith(valid_extensions)]
    
    # Filter out already upscaled files (avoid loops)
    files = [f for f in files if "upscaled" not in f.lower() and "_upscayl_" not in f.lower()]

    if not files:
        print("没有发现需要放大的图片。")
        return

    print(f"发现 {len(files)} 张图片，准备开始批量放大...")
    print(f"使用模型: {model_name}")

    for filename in files:
        input_path = os.path.join(input_dir, filename)
        # Construct output filename
        name, ext = os.path.splitext(filename)
        output_filename = f"{name}_upscaled{ext}"
        output_path = os.path.join(output_dir, output_filename)

        print(f"正在处理: {filename} -> {output_filename}")
        
        # Build command
        cmd = [
            UPSCAYL_BIN,
            "-i", input_path,
            "-o", output_path,
            "-n", model_name,
            "-m", UPSCAYL_MODELS,
            "-f", ext[1:] if ext[1:].lower() in ['png', 'jpg', 'webp'] else 'png'
        ]

        try:
            # Run the command and wait for it to finish
            result = subprocess.run(cmd, check=True, capture_output=True, text=True)
            print(f"完成: {output_filename}")
        except subprocess.CalledProcessError as e:
            print(f"处理 {filename} 时出错:")
            print(e.stderr)

    print("\n所有任务已完成！")
    print(f"结果保存在: {output_dir}")

if __name__ == "__main__":
    # Use the current directory of the script as input_dir
    target_dir = os.path.dirname(os.path.abspath(__file__))
    
    # Check if we are running in the Dev folder and images are elsewhere
    if len(sys.argv) > 1:
        target_dir = sys.argv[1]

    batch_upscale(target_dir, model_name="upscayl-standard-4x")
