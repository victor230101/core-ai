import json
import os
import threading
import tempfile
import time

_STORE_LOCK = threading.RLock()

class SafeJsonStore:

    def __init__(

        self,

        file

    ):

        self.file = file

        folder = os.path.dirname(file)

        if folder:

            os.makedirs(

                folder,

                exist_ok=True

            )

        if not os.path.exists(file):

            self.write({})

    def read(self):

        with _STORE_LOCK:

            try:

                with open(

                    self.file,

                    "r",

                    encoding="utf-8"

                ) as f:

                    return json.load(f)

            except Exception:

                return {}

    def write(

        self,

        data

    ):

        with _STORE_LOCK:

            directory = os.path.dirname(

                self.file

            )

            if not directory:

                directory = "."

            fd,temp_file = tempfile.mkstemp(

                suffix=".tmp",

                dir=directory

            )

            with os.fdopen(

                fd,

                "w",

                encoding="utf-8"

            ) as tmp:

                json.dump(

                    data,

                    tmp,

                    indent=4,

                    ensure_ascii=False

                )

                tmp.flush()

                os.fsync(

                    tmp.fileno()

                )

            #
            # Windows-safe atomic replace
            #

            for _ in range(10):

                try:

                    os.replace(

                        temp_file,

                        self.file

                    )

                    break

                except PermissionError:

                    time.sleep(

                        0.05

                    )

            else:

                raise RuntimeError(

                    "Atomic replace failed"

                )

    def update(

        self,

        updater

    ):

        with _STORE_LOCK:

            data = self.read()

            updater(data)

            self.write(data)
