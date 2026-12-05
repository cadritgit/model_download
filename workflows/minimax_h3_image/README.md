# MiniMax H3 Image — 공식 ComfyUI 워크플로우

Comfy-Org의 공식 템플릿 JSON 3개를 원본 그대로 보관한다. 저장한 JSON을 ComfyUI 캔버스에 드래그해서 연다. 영상용 MiniMax H3 워크플로우는 이 폴더의 대상이 아니다.[3]

- [텍스트로 이미지 생성](image_minimax_h3_image_t2i.json) — 텍스트 프롬프트로 새 이미지를 생성한다.
- [이미지 편집](image_minimax_h3_image_edit.json) — `Load Image`에서 편집할 이미지로 교체한다.
- [인물 교체](image_minimax_h3_image_character_swap.json) — 원본과 참조 인물 이미지를 넣는다. 워크플로우가 사용하는 [`h3_image_character_swap_v1.safetensors`](https://huggingface.co/akatz-ai/MiniMax-H3-Image-Character-Swap-LoRA/blob/ddbf0193e2d7982e7c71ba8a119bfb981ebb4fd5/h3_image_character_swap_v1.safetensors)는 [이미지 모델 설치 스크립트](../../setup_minimax_h3_image.sh)가 `ComfyUI/models/loras/`에 자동으로 받는다. 이미 설치했다면 같은 스크립트를 다시 실행하면 된다.[3]

## 실행 전 확인

- 공식 문서 기준 ComfyUI 0.45.0 이상. 내장 템플릿 라이브러리에서 열 때는 생성·편집에 템플릿 팩 0.11.104 이상, 인물 교체에 0.11.115 이상이 필요하다.[1]
- [이미지 모델 설치 스크립트](../../setup_minimax_h3_image.sh)의 기본 구성에는 Prompt Enhancer용 Qwen 3.5 9B가 없다. 생성·편집 템플릿은 기본적으로 확장이 켜져 있으므로, 기본 구성으로 설치했다면 워크플로우에서 끈다. 확장기를 사용할 경우 설치 스크립트에 `--prompt-enhancer`를 붙인다.[1]
- JSON과 [원본 MIT 라이선스](LICENSE)만 보관한다. 모델 가중치와 예제 입력 이미지는 포함하지 않았다. 모델 가중치에는 별도 라이선스가 적용되며 대한민국은 적용 지역에서 제외된다.[2]
- 원본 JSON의 파싱과 그래프 링크 양 끝의 노드 존재 여부를 확인했다. ComfyUI에서 실행하거나 생성 결과를 검증하지는 않았다.

## 원본 SHA-256

```text
291fa2392a20cb066dd19e0def89caf6659a0a3a888e00f3226131381a7cf8f1  image_minimax_h3_image_t2i.json
3f3f00ecf81517bdec1d5413173dfecc30dd7855b03d34de9244e038b1b52850  image_minimax_h3_image_edit.json
bbf3fa70c28ece6cdbf744300721e896cdc435d1cb9e97fdd29663116a0fd7ed  image_minimax_h3_image_character_swap.json
```

## Sources

[1] https://docs.comfy.org/tutorials/image/minimax/minimax-h3-image
[2] https://huggingface.co/MiniMaxAI/MiniMax-H3-Image/blob/main/LICENSE
[3] https://github.com/Comfy-Org/workflow_templates/tree/be42bbea934d80421cbb5b3c3959850af54f46bd/templates
