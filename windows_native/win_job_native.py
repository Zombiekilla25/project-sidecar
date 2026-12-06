"""Direct Win32 Job Object binding adapted from the retained R4 CPU fixture."""
import ctypes
import subprocess
import time
from ctypes import wintypes

ERROR_ALREADY_EXISTS = 183
JOB_OBJECT_QUERY = 0x0004
JOB_OBJECT_TERMINATE = 0x0008
JOB_OBJECT_LIMIT_ACTIVE_PROCESS = 0x0008
JOB_OBJECT_LIMIT_PROCESS_MEMORY = 0x0100
JOB_OBJECT_LIMIT_JOB_MEMORY = 0x0200
JOB_OBJECT_LIMIT_KILL_ON_JOB_CLOSE = 0x2000
CPU_RATE_CONTROL_ENABLE = 0x1
CPU_RATE_CONTROL_HARD_CAP = 0x4
CREATE_SUSPENDED = 0x00000004
CREATE_UNICODE_ENVIRONMENT = 0x00000400
CREATE_NO_WINDOW = 0x08000000
STARTF_USESHOWWINDOW = 0x00000001
STARTF_USESTDHANDLES = 0x00000100
SW_HIDE = 0
INFINITE = 0xFFFFFFFF
WAIT_OBJECT_0 = 0
WAIT_TIMEOUT = 258
STILL_ACTIVE = 259
EXIT_FAILURE = 1
INVALID_HANDLE_VALUE = ctypes.c_void_p(-1).value


class IO_COUNTERS(ctypes.Structure):
    _fields_ = [("ReadOperationCount", ctypes.c_ulonglong),
                ("WriteOperationCount", ctypes.c_ulonglong),
                ("OtherOperationCount", ctypes.c_ulonglong),
                ("ReadTransferCount", ctypes.c_ulonglong),
                ("WriteTransferCount", ctypes.c_ulonglong),
                ("OtherTransferCount", ctypes.c_ulonglong)]


class BASIC_LIMIT_INFORMATION(ctypes.Structure):
    _fields_ = [("PerProcessUserTimeLimit", ctypes.c_longlong),
                ("PerJobUserTimeLimit", ctypes.c_longlong),
                ("LimitFlags", wintypes.DWORD),
                ("MinimumWorkingSetSize", ctypes.c_size_t),
                ("MaximumWorkingSetSize", ctypes.c_size_t),
                ("ActiveProcessLimit", wintypes.DWORD),
                ("Affinity", ctypes.c_size_t),
                ("PriorityClass", wintypes.DWORD),
                ("SchedulingClass", wintypes.DWORD)]


class EXTENDED_LIMIT_INFORMATION(ctypes.Structure):
    _fields_ = [("BasicLimitInformation", BASIC_LIMIT_INFORMATION),
                ("IoInfo", IO_COUNTERS),
                ("ProcessMemoryLimit", ctypes.c_size_t),
                ("JobMemoryLimit", ctypes.c_size_t),
                ("PeakProcessMemoryUsed", ctypes.c_size_t),
                ("PeakJobMemoryUsed", ctypes.c_size_t)]


class CPU_RATE_CONTROL_INFORMATION(ctypes.Structure):
    _fields_ = [("ControlFlags", wintypes.DWORD), ("CpuRate", wintypes.DWORD)]


class BASIC_ACCOUNTING_INFORMATION(ctypes.Structure):
    _fields_ = [("TotalUserTime", ctypes.c_longlong),
                ("TotalKernelTime", ctypes.c_longlong),
                ("ThisPeriodTotalUserTime", ctypes.c_longlong),
                ("ThisPeriodTotalKernelTime", ctypes.c_longlong),
                ("TotalPageFaults", wintypes.DWORD),
                ("TotalProcesses", wintypes.DWORD),
                ("ActiveProcesses", wintypes.DWORD),
                ("TotalTerminatedProcesses", wintypes.DWORD)]


class STARTUPINFO(ctypes.Structure):
    _fields_ = [("cb", wintypes.DWORD), ("lpReserved", wintypes.LPWSTR),
                ("lpDesktop", wintypes.LPWSTR), ("lpTitle", wintypes.LPWSTR),
                ("dwX", wintypes.DWORD), ("dwY", wintypes.DWORD),
                ("dwXSize", wintypes.DWORD), ("dwYSize", wintypes.DWORD),
                ("dwXCountChars", wintypes.DWORD), ("dwYCountChars", wintypes.DWORD),
                ("dwFillAttribute", wintypes.DWORD), ("dwFlags", wintypes.DWORD),
                ("wShowWindow", wintypes.WORD), ("cbReserved2", wintypes.WORD),
                ("lpReserved2", ctypes.POINTER(ctypes.c_ubyte)),
                ("hStdInput", wintypes.HANDLE), ("hStdOutput", wintypes.HANDLE),
                ("hStdError", wintypes.HANDLE)]


class PROCESS_INFORMATION(ctypes.Structure):
    _fields_ = [("hProcess", wintypes.HANDLE), ("hThread", wintypes.HANDLE),
                ("dwProcessId", wintypes.DWORD), ("dwThreadId", wintypes.DWORD)]


kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)
kernel32.CreateJobObjectW.argtypes = [ctypes.c_void_p, wintypes.LPCWSTR]
kernel32.CreateJobObjectW.restype = wintypes.HANDLE
kernel32.SetInformationJobObject.argtypes = [wintypes.HANDLE, ctypes.c_int, ctypes.c_void_p, wintypes.DWORD]
kernel32.SetInformationJobObject.restype = wintypes.BOOL
kernel32.QueryInformationJobObject.argtypes = [wintypes.HANDLE, ctypes.c_int, ctypes.c_void_p, wintypes.DWORD, ctypes.POINTER(wintypes.DWORD)]
kernel32.QueryInformationJobObject.restype = wintypes.BOOL
kernel32.AssignProcessToJobObject.argtypes = [wintypes.HANDLE, wintypes.HANDLE]
kernel32.AssignProcessToJobObject.restype = wintypes.BOOL
kernel32.TerminateJobObject.argtypes = [wintypes.HANDLE, wintypes.UINT]
kernel32.TerminateJobObject.restype = wintypes.BOOL
kernel32.TerminateProcess.argtypes = [wintypes.HANDLE, wintypes.UINT]
kernel32.TerminateProcess.restype = wintypes.BOOL
kernel32.CreateProcessW.argtypes = [wintypes.LPCWSTR, wintypes.LPWSTR, ctypes.c_void_p, ctypes.c_void_p, wintypes.BOOL,
                                   wintypes.DWORD, ctypes.c_void_p, wintypes.LPCWSTR,
                                   ctypes.POINTER(STARTUPINFO), ctypes.POINTER(PROCESS_INFORMATION)]
kernel32.CreateProcessW.restype = wintypes.BOOL
kernel32.ResumeThread.argtypes = [wintypes.HANDLE]
kernel32.ResumeThread.restype = wintypes.DWORD
kernel32.WaitForSingleObject.argtypes = [wintypes.HANDLE, wintypes.DWORD]
kernel32.WaitForSingleObject.restype = wintypes.DWORD
kernel32.GetExitCodeProcess.argtypes = [wintypes.HANDLE, ctypes.POINTER(wintypes.DWORD)]
kernel32.GetExitCodeProcess.restype = wintypes.BOOL
kernel32.CloseHandle.argtypes = [wintypes.HANDLE]
kernel32.CloseHandle.restype = wintypes.BOOL
kernel32.CreateFileW.argtypes = [wintypes.LPCWSTR, wintypes.DWORD, wintypes.DWORD, ctypes.c_void_p,
                                 wintypes.DWORD, wintypes.DWORD, wintypes.HANDLE]
kernel32.CreateFileW.restype = wintypes.HANDLE
kernel32.SetHandleInformation.argtypes = [wintypes.HANDLE, wintypes.DWORD, wintypes.DWORD]
kernel32.SetHandleInformation.restype = wintypes.BOOL


def fail(message):
    raise RuntimeError(message)


def query_job(job, info_class, structure):
    value = structure()
    if not kernel32.QueryInformationJobObject(job, info_class, ctypes.byref(value), ctypes.sizeof(value), None):
        raise ctypes.WinError(ctypes.get_last_error())
    return value


def require(condition, message):
    if not condition:
        fail(message)


kernel32.GetTickCount64.restype = ctypes.c_ulonglong


class MEMORYSTATUSEX(ctypes.Structure):
    _fields_ = [("length", wintypes.DWORD), ("load", wintypes.DWORD)] + [
        (name, ctypes.c_ulonglong)
        for name in ("total_phys", "avail_phys", "total_page", "avail_page",
                     "total_virtual", "avail_virtual", "avail_extended")
    ]


kernel32.GlobalMemoryStatusEx.argtypes = [ctypes.POINTER(MEMORYSTATUSEX)]
kernel32.GlobalMemoryStatusEx.restype = wintypes.BOOL


def checked(ok):
    if not ok:
        raise ctypes.WinError(ctypes.get_last_error())


def check_host(boot_epoch, min_available):
    memory = MEMORYSTATUSEX()
    memory.length = ctypes.sizeof(memory)
    checked(kernel32.GlobalMemoryStatusEx(ctypes.byref(memory)))
    require(abs(time.time() - kernel32.GetTickCount64() / 1000 - boot_epoch) <= 10,
            "boot identity changed or clock diverged")
    require(memory.avail_phys >= min_available, "available physical memory below guard")


class NativeJob:
    def __init__(self, allocation_id, limits):
        require(tuple(map(ctypes.sizeof, (BASIC_LIMIT_INFORMATION, EXTENDED_LIMIT_INFORMATION,
                BASIC_ACCOUNTING_INFORMATION, STARTUPINFO, PROCESS_INFORMATION))) ==
                (64, 144, 48, 104, 24), "unsupported Win32 structure layout")
        self.limits = limits
        self.child = PROCESS_INFORMATION()
        self.assigned = False
        ctypes.set_last_error(0)
        self.handle = kernel32.CreateJobObjectW(None, "Local\\SidecarCompile-" + allocation_id)
        checked(self.handle)
        if ctypes.get_last_error() == ERROR_ALREADY_EXISTS:
            self.close()
            fail("named job already exists")

    def configure(self):
        self.flags = (JOB_OBJECT_LIMIT_KILL_ON_JOB_CLOSE | JOB_OBJECT_LIMIT_PROCESS_MEMORY |
                      JOB_OBJECT_LIMIT_JOB_MEMORY | JOB_OBJECT_LIMIT_ACTIVE_PROCESS)
        limits = EXTENDED_LIMIT_INFORMATION()
        limits.BasicLimitInformation.LimitFlags = self.flags
        limits.BasicLimitInformation.ActiveProcessLimit = self.limits["job_active_process_limit"]
        limits.ProcessMemoryLimit = limits.JobMemoryLimit = self.limits["job_commit_limit_bytes"]
        checked(kernel32.SetInformationJobObject(self.handle, 9, ctypes.byref(limits), ctypes.sizeof(limits)))
        cpu = CPU_RATE_CONTROL_INFORMATION(CPU_RATE_CONTROL_ENABLE | CPU_RATE_CONTROL_HARD_CAP,
                                           self.limits["job_cpu_rate_units"])
        checked(kernel32.SetInformationJobObject(self.handle, 15, ctypes.byref(cpu), ctypes.sizeof(cpu)))
        self.verify()

    def verify(self):
        limit = query_job(self.handle, 9, EXTENDED_LIMIT_INFORMATION)
        basic = limit.BasicLimitInformation
        cpu = query_job(self.handle, 15, CPU_RATE_CONTROL_INFORMATION)
        require(basic.LimitFlags == self.flags
                and basic.ActiveProcessLimit == self.limits["job_active_process_limit"]
                and limit.ProcessMemoryLimit == limit.JobMemoryLimit == self.limits["job_commit_limit_bytes"]
                and cpu.ControlFlags == (CPU_RATE_CONTROL_ENABLE | CPU_RATE_CONTROL_HARD_CAP)
                and cpu.CpuRate == self.limits["job_cpu_rate_units"], "Job Object limit drift")

    def assign_suspended(self, argv, cwd, env):
        startup = STARTUPINFO()
        startup.cb = ctypes.sizeof(startup)
        block = "\0".join(f"{key}={value}" for key, value in sorted(env.items(), key=lambda row: row[0].upper()))
        checked(kernel32.CreateProcessW(
            argv[0], ctypes.create_unicode_buffer(subprocess.list2cmdline(argv)),
            None, None, False, CREATE_SUSPENDED | CREATE_UNICODE_ENVIRONMENT | CREATE_NO_WINDOW,
            ctypes.create_unicode_buffer(block + "\0\0"), str(cwd), ctypes.byref(startup),
            ctypes.byref(self.child)))
        checked(kernel32.AssignProcessToJobObject(self.handle, self.child.hProcess))
        self.assigned = True

    def resume(self):
        require(kernel32.ResumeThread(self.child.hThread) == 1, "unexpected suspension count")

    def active(self):
        return query_job(self.handle, 1, BASIC_ACCOUNTING_INFORMATION).ActiveProcesses

    def exit_code(self):
        status = wintypes.DWORD()
        checked(kernel32.GetExitCodeProcess(self.child.hProcess, ctypes.byref(status)))
        return status.value

    def stop(self, deadline):
        if not self.child.hProcess:
            return
        if self.assigned:
            if self.active():
                checked(kernel32.TerminateJobObject(self.handle, EXIT_FAILURE))
            while self.active() and time.monotonic() < deadline:
                time.sleep(0.025)
            require(self.active() == 0, "job did not drain")
        elif kernel32.WaitForSingleObject(self.child.hProcess, 0) != WAIT_OBJECT_0:
            checked(kernel32.TerminateProcess(self.child.hProcess, EXIT_FAILURE))
        remaining = max(0, int(1000 * (deadline - time.monotonic())))
        require(kernel32.WaitForSingleObject(self.child.hProcess, remaining) == WAIT_OBJECT_0,
                "compiler was not reaped")

    def close(self):
        for handle in (self.handle, self.child.hThread, self.child.hProcess):
            if handle:
                kernel32.CloseHandle(handle)
