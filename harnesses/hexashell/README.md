# HexaShell

실험에 쓰는 하네스를 이 컴퓨터나 다른 컴퓨터에 똑같이 설치하기 위한 폴더다. HexaShell의 코드는 여기에 복사하지 않고 커밋으로 고정한다.

| 파일 | 내용 |
|---|---|
| `lock.yml` | HexaShell, robocasa, robosuite, SAM 3의 커밋, 파이썬 버전, 키친 파일 수 |
| `requirements/*.txt` | uv 환경 세 개(`policy`, `bench-robocasa`, `sam3`)의 정확한 패키지 버전 |
| `setup.sh` | 설치와 검사 |

```bash
harnesses/hexashell/setup.sh            # 설치. 키친 23 GB를 함께 받는다
harnesses/hexashell/setup.sh --check    # 락과 다른 점이 있으면 알려 준다. 아무것도 바꾸지 않는다
```

기본 위치는 `~/dev/HexaShell`이고 `HEXASHELL_HOME`으로 바꿀 수 있다. 필요한 프로그램은 `uv`, `git`, `ffmpeg`, `bwrap`, `agy`, NVIDIA GPU다.

- robocasa에는 HexaShell이 제공하는 패치만 적용한다. 그 밖에는 고치지 않는다.
- SAM 3 가중치는 Hugging Face에서 접근 승인을 받아야 한다. 승인 뒤 `hf download facebook/sam3 sam3.pt --local-dir ~/dev/HexaShell/checkpoints`로 받는다.
- 커밋을 올릴 때는 `lock.yml`을 바꾸고 새 하위 실험 번호로 실행한다. 이전 결과와 섞지 않는다.
