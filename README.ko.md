# Sysruna / podtap

엄격한 미니앱 매니페스트 검증과 무상태 결제 인텐트 드래프팅을 제공하는 앱 런타임 게이트웨이(`:8805`)입니다.

[English README](./README.md) · [`llms.txt`](./llms.txt) · [`llms-full.txt`](./llms-full.txt) · [서비스 매니페스트](./manifest/sysruna-service.json) · [쇼케이스](https://www.sysruna.com/oss/podtap?lang=ko)

## 핵심 기능
- 미니앱 매니페스트 검증 및 등록 게이트웨이
- 결제 자격증명을 저장하지 않는 무상태 체크아웃 인텐트 작성
- 독립 컨테이너(`:8805`) 및 Stateless MCP `2026-07-28` 인터페이스

## 빠른 시작
```bash
git clone https://github.com/Sysruna/podtap.git
```

## 생태계 호환성 및 라이선스
- **독립 실행 우선**: 다른 모듈 없이 단독으로 설치·실행·검증할 수 있습니다.
- **공통 계약**: Draft 2020-12 JSON Schema(`v0.2.2` 바이트 잠금) 및 RFC 9457 Problem Details 준수.
- **MSA 오케스트레이션**: [`Sysruna/ereon`](https://github.com/Sysruna/ereon) 뒤에 표준 HTTP/MCP 인터페이스로 연결됩니다.
- **라이선스 및 기여**: `Apache-2.0` (`git commit -s` DCO 1.1 서명 필수). 보안 제보: [`SECURITY.md`](./SECURITY.md) / `space@sysruna.com`.
