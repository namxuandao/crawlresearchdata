from __future__ import annotations

import uvicorn

from agv3.api.app import build_app
from agv3.config.env import settings


def main() -> None:
    app = build_app()
    uvicorn.run(app, host="0.0.0.0", port=settings.port, log_level=settings.log_level)


if __name__ == "__main__":
    main()
