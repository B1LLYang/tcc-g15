"""Read the first NVIDIA GPU on Windows using the installed driver."""
import atexit
import ctypes
import time
from typing import Optional


class NvidiaTemperature:
    def __init__(self):
        self._nvml = None
        self._retry_at = 0.0

    def read(self) -> Optional[int]:
        if time.monotonic() < self._retry_at:
            return None
        try:
            if self._nvml is None:
                # LOAD_LIBRARY_SEARCH_SYSTEM32 excludes the current directory.
                lib = ctypes.WinDLL("nvml.dll", winmode=0x800)
                shutdown = lib.nvmlShutdown
                if lib.nvmlInit_v2() != 0:
                    self._retry_at = time.monotonic() + 10
                    return None
                self._nvml = lib
                atexit.register(shutdown)

            device = ctypes.c_void_p()
            temp = ctypes.c_uint()
            # Reacquire the handle after sleep or a graphics driver reset.
            if self._nvml.nvmlDeviceGetHandleByIndex_v2(0, ctypes.byref(device)) != 0:
                return None
            if self._nvml.nvmlDeviceGetTemperature(device, 0, ctypes.byref(temp)) == 0:
                if 0 < temp.value <= 125:
                    return temp.value
        except (AttributeError, OSError):
            self._retry_at = time.monotonic() + 10
        return None
