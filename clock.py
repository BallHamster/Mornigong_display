#!/usr/bin/env python3

import logging
import sys
import time
from datetime import datetime
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


DRIVER_LIBRARY = Path(
    "/opt/e-Paper/RaspberryPi_JetsonNano/python/lib"
)

FONT_PATH = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_SIZE = 190

#Set your preferred resulotion, mine is this#
WIDTH = 880
HEIGHT = 528

LOG_LEVEL = logging.INFO


if str(DRIVER_LIBRARY) not in sys.path:
    sys.path.insert(0, str(DRIVER_LIBRARY))

try:
    from waveshare_epd import epd7in5b_HD
except ImportError as exc:
    raise SystemExit(
        "Could not import epd7in5b_HD. Check that the Waveshare e-Paper "
        f"repository is installed at {DRIVER_LIBRARY}."
    ) from exc



def make_clock_image(width: int, height: int) -> Image.Image:
    image = Image.new("1", (width, height), 255)
    draw = ImageDraw.Draw(image)

    font = ImageFont.truetype(FONT_PATH, FONT_SIZE)
    clock_text = datetime.now().strftime("%H:%M")

    left, top, right, bottom = draw.textbbox((0, 0), clock_text, font=font)
    text_width = right - left
    text_height = bottom - top

    x = (width - text_width) // 2 - left
    y = (height - text_height) // 2 - top

    draw.text((x, y), clock_text, font=font, fill=0)
    return image


def seconds_until_next_minute() -> float:
    now = time.time()
    return max(0.05, 60.0 - (now % 60.0))


def main() -> None:
    logging.basicConfig(
        level=LOG_LEVEL,
        format="%(asctime)s %(levelname)s: %(message)s",
    )

    epd = epd7in5b_HD.EPD()
    width = getattr(epd, "width", WIDTH)
    height = getattr(epd, "height", HEIGHT)

    logging.info("Starting e-paper clock (%s x %s)", width, height)

    try:
        logging.info("Initializing display")
        epd.init()

        white_plane = Image.new("1", (width, height), 255)
        red_buffer = epd.getbuffer(white_plane)

        while True:
            clock_image = make_clock_image(width, height)
            black_buffer = epd.getbuffer(clock_image)

            logging.info("Displaying %s", datetime.now().strftime("%H:%M"))
            epd.display(black_buffer, red_buffer)

            time.sleep(seconds_until_next_minute())

    except KeyboardInterrupt:
        logging.info("Interrupted; stopping clock")

    finally:
        try:
            logging.info("Putting display into sleep mode")
            epd.sleep()
        except Exception:
            logging.exception("Display sleep command failed")
        finally:
            try:
                epd.Dev_exit()
            except (AttributeError, Exception):
                pass


if __name__ == "__main__":
    main()
