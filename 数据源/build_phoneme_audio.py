# -*- coding: utf-8 -*-
"""构建脚本（可选，离线运行）：用 Piper + VCTK 英式模型合成 48 音素音频 → 音素音频.json

不是构建页面的必需步骤（音素音频.json 已入库）；仅在需要重做音频时运行。
依赖（临时虚拟环境或 --target 目录均可）：
    pip install piper-tts onnxruntime imageio-ffmpeg
模型（VCTK 语料，CC BY 4.0）：
    https://huggingface.co/rhasspy/piper-voices/tree/main/en/en_GB/vctk/medium
    需要 en_GB-vctk-medium.onnx 与 en_GB-vctk-medium.onnx.json（放到本地模型目录，例如 C:/Temp/piper_models/vctk.onnx 与 vctk.onnx.json）
用法（示例）：
    set PYTHONPATH=C:\\Temp\\piper_pkgs
    python 数据源/build_phoneme_audio.py
可用环境变量 PIPER_MODEL 指向 .onnx 路径（默认 C:/Users/Administrator/AppData/Local/Temp/piper_models/vctk.onnx）。
详见 音素音频-LICENSE.txt。
"""
import base64
import io
import json
import os
import subprocess
import sys
import tempfile
import wave
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import 语音  # noqa: E402

try:
    from piper import PiperVoice, SynthesisConfig
except ImportError:
    raise SystemExit('缺少 piper-tts：pip install piper-tts（可从临时目录 PYTHONPATH 加载）')
try:
    import imageio_ffmpeg
except ImportError:
    raise SystemExit('缺少 imageio-ffmpeg：pip install imageio-ffmpeg')

MODEL = os.environ.get('PIPER_MODEL', r'C:/Users/Administrator/AppData/Local/Temp/piper_models/vctk.onnx')
AF = ('silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.02,'
      'areverse,' + 'silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.02,areverse')
FF = imageio_ffmpeg.get_ffmpeg_exe()


def to_phonemes(sym):
    """IPA 符号 → Piper/espeak 音素序列：r→ɹ，g→ɡ。"""
    return ['ɹ' if c == 'r' else ('ɡ' if c == 'g' else c) for c in sym]


def main():
    voice = PiperVoice.load(MODEL)
    known = set(voice.config.phoneme_id_map)
    out = {}
    total = 0
    with tempfile.TemporaryDirectory() as tmp:
        for row in 语音.PHONEMES:
            sym = row[0]
            ph = to_phonemes(sym)
            missing = [p for p in ph if p not in known]
            if missing:
                raise SystemExit('模型音素表缺少 %s（%s）' % (missing, sym))
            audio = voice.phoneme_ids_to_audio(voice.phonemes_to_ids(ph), SynthesisConfig())
            pcm = (np.clip(audio, -1.0, 1.0) * 32767.0).astype(np.int16)
            wav = Path(tmp) / 'raw.wav'
            with wave.open(str(wav), 'wb') as w:
                w.setnchannels(1)
                w.setsampwidth(2)
                w.setframerate(voice.config.sample_rate)
                w.writeframes(pcm.tobytes())
            mp3 = Path(tmp) / 'out.mp3'
            subprocess.run([FF, '-y', '-v', 'error', '-i', str(wav), '-af', AF,
                            '-ac', '1', '-ar', '22050', '-codec:a', 'libmp3lame', '-b:a', '32k', str(mp3)], check=True)
            b = mp3.read_bytes()
            total += len(b)
            out[sym] = 'data:audio/mpeg;base64,' + base64.b64encode(b).decode('ascii')
    data = {
        'meta': {
            'ver': '1.0',
            'count': len(out),
            'format': 'audio/mpeg (mp3, mono 22050 Hz, 32 kbps)',
            'source': 'Synthesized with Piper 1.9.2 using the en_GB-vctk-medium voice model (VCTK corpus, University of Edinburgh, CC BY 4.0) from espeak IPA phonemes.',
            'license': 'VCTK corpus: CC BY 4.0. Piper tool (GPL-3.0) used at build time only. See 音素音频-LICENSE.txt.'
        },
        'audio': out,
    }
    with io.open(HERE / '音素音频.json', 'w', encoding='utf-8', newline='\n') as f:
        json.dump(data, f, ensure_ascii=False, separators=(',', ':'))
    print('phonemes', len(out), 'mp3 bytes', total, 'json', os.path.getsize(HERE / '音素音频.json'))


if __name__ == '__main__':
    main()
