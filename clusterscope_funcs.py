"""مولّد تلقائياً — مكتبة clusterscope لـ APL.

مكتبة clusterscope للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية clusterscope، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CLUSTERSCOPE_FUNCS = {
    "كلوستيرسكوب_بارسير_بارس_ميموري_إلى_جب": "clusterscope.parser.parse_memory_to_gb",
    "كلوستيرسكوب_جوب_معلومات_جوب_معلومات": "clusterscope.job_info.JobInfo",
    "كلوستيرسكوب_جوب_معلومات_جوب_معلومات_جلب_جلوبال_رانك": "clusterscope.job_info.JobInfo.get_global_rank",
    "كلوستيرسكوب_جوب_معلومات_جوب_معلومات_جلب_جوب_اسم": "clusterscope.job_info.JobInfo.get_job_name",
    "كلوستيرسكوب_جوب_معلومات_جوب_معلومات_جلب_جوب_يد": "clusterscope.job_info.JobInfo.get_job_id",
    "كلوستيرسكوب_جوب_معلومات_جوب_معلومات_جلب_لوكال_رانك": "clusterscope.job_info.JobInfo.get_local_rank",
    "كلوستيرسكوب_جوب_معلومات_جوب_معلومات_جلب_ماستير_ادر": "clusterscope.job_info.JobInfo.get_master_addr",
    "كلوستيرسكوب_جوب_معلومات_جوب_معلومات_جلب_ماستير_بورت": "clusterscope.job_info.JobInfo.get_master_port",
    "كلوستيرسكوب_جوب_معلومات_جوب_معلومات_جلب_هل_رانك_زيرو": "clusterscope.job_info.JobInfo.get_is_rank_zero",
    "كلوستيرسكوب_جوب_معلومات_جوب_معلومات_جلب_ورلد_حجم": "clusterscope.job_info.JobInfo.get_world_size",
    "كلوستيرسكوب_جوب_معلومات_جوب_معلومات_ضبط_تورتش_ديستريبوتيد_ينف_فروم_سلورم": "clusterscope.job_info.JobInfo.set_torch_distributed_env_from_slurm",
    "كلوستيرسكوب_ذاكرة_مؤقتة_حمّل": "clusterscope.cache.load",
    "كلوستيرسكوب_ذاكرة_مؤقتة_ساف": "clusterscope.cache.save",
    "كلوستيرسكوب_ذاكرة_مؤقتة_فس_ذاكرة_مؤقتة": "clusterscope.cache.fs_cache",
    "كلوستيرسكوب_شيل_شغّل_كلي": "clusterscope.shell.run_cli",
    "كلوستيرسكوب_فاليدات_جوب_جين_تاسك_سلورم_فاليداتور": "clusterscope.validate.job_gen_task_slurm_validator",
    "كلوستيرسكوب_فاليدات_فاليدات_قسّم_يكسيستس": "clusterscope.validate.validate_partition_exists",
    "كلوستيرسكوب_كلوستير_معلومات_AWS_كلوستير_معلومات": "clusterscope.cluster_info.AWSClusterInfo",
    "كلوستيرسكوب_كلوستير_معلومات_AWS_كلوستير_معلومات_جلب_اوس_نكل_سيتينجس": "clusterscope.cluster_info.AWSClusterInfo.get_aws_nccl_settings",
    "كلوستيرسكوب_كلوستير_معلومات_AWS_كلوستير_معلومات_هل_اوس_كلوستير": "clusterscope.cluster_info.AWSClusterInfo.is_aws_cluster",
    "كلوستيرسكوب_كلوستير_معلومات_CPU_معلومات": "clusterscope.cluster_info.CPUInfo",
    "كلوستيرسكوب_كلوستير_معلومات_GPU_معلومات": "clusterscope.cluster_info.GPUInfo",
    "كلوستيرسكوب_كلوستير_معلومات_داروين_معلومات": "clusterscope.cluster_info.DarwinInfo",
    "كلوستيرسكوب_كلوستير_معلومات_داروين_معلومات_جلب_كبو_عدد": "clusterscope.cluster_info.DarwinInfo.get_cpu_count",
    "كلوستيرسكوب_كلوستير_معلومات_داروين_معلومات_جلب_ميم_MB": "clusterscope.cluster_info.DarwinInfo.get_mem_MB",
    "كلوستيرسكوب_كلوستير_معلومات_ريساورك_شاب": "clusterscope.cluster_info.ResourceShape",
    "كلوستيرسكوب_كلوستير_معلومات_ريساورك_شاب_إلى_جسون": "clusterscope.cluster_info.ResourceShape.to_json",
    "كلوستيرسكوب_كلوستير_معلومات_ريساورك_شاب_إلى_سباتش": "clusterscope.cluster_info.ResourceShape.to_sbatch",
    "كلوستيرسكوب_كلوستير_معلومات_ريساورك_شاب_إلى_سرون": "clusterscope.cluster_info.ResourceShape.to_srun",
    "كلوستيرسكوب_كلوستير_معلومات_ريساورك_شاب_إلى_سوبميتيت": "clusterscope.cluster_info.ResourceShape.to_submitit",
    "كلوستيرسكوب_كلوستير_معلومات_ريساورك_شاب_إلى_قاموس": "clusterscope.cluster_info.ResourceShape.to_dict",
    "كلوستيرسكوب_كلوستير_معلومات_سلورم_كلوستير_معلومات": "clusterscope.cluster_info.SlurmClusterInfo",
    "كلوستيرسكوب_كلوستير_معلومات_سلورم_كلوستير_معلومات_جلب_أقصى_جوب_ليفيتيم": "clusterscope.cluster_info.SlurmClusterInfo.get_max_job_lifetime",
    "كلوستيرسكوب_كلوستير_معلومات_سلورم_كلوستير_معلومات_جلب_تمب_دير": "clusterscope.cluster_info.SlurmClusterInfo.get_tmp_dir",
    "كلوستيرسكوب_كلوستير_معلومات_سلورم_كلوستير_معلومات_جلب_جبو_جينيراتيون_اند_عدد": "clusterscope.cluster_info.SlurmClusterInfo.get_gpu_generation_and_count",
    "كلوستيرسكوب_كلوستير_معلومات_سلورم_كلوستير_معلومات_جلب_جبو_جينيراتيونس": "clusterscope.cluster_info.SlurmClusterInfo.get_gpu_generations",
    "كلوستيرسكوب_كلوستير_معلومات_سلورم_كلوستير_معلومات_جلب_سلورم_فيرسيون": "clusterscope.cluster_info.SlurmClusterInfo.get_slurm_version",
    "كلوستيرسكوب_كلوستير_معلومات_سلورم_كلوستير_معلومات_جلب_كبوس_بير_نود": "clusterscope.cluster_info.SlurmClusterInfo.get_cpus_per_node",
    "كلوستيرسكوب_كلوستير_معلومات_سلورم_كلوستير_معلومات_جلب_كلوستير_اسم": "clusterscope.cluster_info.SlurmClusterInfo.get_cluster_name",
    "كلوستيرسكوب_كلوستير_معلومات_سلورم_كلوستير_معلومات_جلب_ميم_بير_نود_MB": "clusterscope.cluster_info.SlurmClusterInfo.get_mem_per_node_MB",
    "كلوستيرسكوب_كلوستير_معلومات_سلورم_كلوستير_معلومات_فيريفي_سلورم_افيلابل": "clusterscope.cluster_info.SlurmClusterInfo.verify_slurm_available",
    "كلوستيرسكوب_كلوستير_معلومات_سلورم_كلوستير_معلومات_يملك_جبو_نوع": "clusterscope.cluster_info.SlurmClusterInfo.has_gpu_type",
    "كلوستيرسكوب_كلوستير_معلومات_لوكال_نود_معلومات": "clusterscope.cluster_info.LocalNodeInfo",
    "كلوستيرسكوب_كلوستير_معلومات_لوكال_نود_معلومات_جلب_امد_جبو_معلومات": "clusterscope.cluster_info.LocalNodeInfo.get_amd_gpu_info",
    "كلوستيرسكوب_كلوستير_معلومات_لوكال_نود_معلومات_جلب_تمب_دير": "clusterscope.cluster_info.LocalNodeInfo.get_tmp_dir",
    "كلوستيرسكوب_كلوستير_معلومات_لوكال_نود_معلومات_جلب_جبو_جينيراتيون_اند_عدد": "clusterscope.cluster_info.LocalNodeInfo.get_gpu_generation_and_count",
    "كلوستيرسكوب_كلوستير_معلومات_لوكال_نود_معلومات_جلب_كبو_عدد": "clusterscope.cluster_info.LocalNodeInfo.get_cpu_count",
    "كلوستيرسكوب_كلوستير_معلومات_لوكال_نود_معلومات_جلب_ميم_MB": "clusterscope.cluster_info.LocalNodeInfo.get_mem_MB",
    "كلوستيرسكوب_كلوستير_معلومات_لوكال_نود_معلومات_جلب_نفيديا_جبو_معلومات": "clusterscope.cluster_info.LocalNodeInfo.get_nvidia_gpu_info",
    "كلوستيرسكوب_كلوستير_معلومات_لوكال_نود_معلومات_يملك_امد_جبوس": "clusterscope.cluster_info.LocalNodeInfo.has_amd_gpus",
    "كلوستيرسكوب_كلوستير_معلومات_لوكال_نود_معلومات_يملك_جبو_نوع": "clusterscope.cluster_info.LocalNodeInfo.has_gpu_type",
    "كلوستيرسكوب_كلوستير_معلومات_لوكال_نود_معلومات_يملك_نفيديا_جبوس": "clusterscope.cluster_info.LocalNodeInfo.has_nvidia_gpus",
    "كلوستيرسكوب_كلوستير_معلومات_لينوكس_معلومات": "clusterscope.cluster_info.LinuxInfo",
    "كلوستيرسكوب_كلوستير_معلومات_لينوكس_معلومات_جلب_كبو_عدد": "clusterscope.cluster_info.LinuxInfo.get_cpu_count",
    "كلوستيرسكوب_كلوستير_معلومات_لينوكس_معلومات_جلب_ميم_MB": "clusterscope.cluster_info.LinuxInfo.get_mem_MB",
    "كلوستيرسكوب_كلوستير_معلومات_ميم_معلومات": "clusterscope.cluster_info.MemInfo",
    "كلوستيرسكوب_كلوستير_معلومات_ونيفيد_معلومات": "clusterscope.cluster_info.UnifiedInfo",
    "كلوستيرسكوب_كلوستير_معلومات_ونيفيد_معلومات_جلب_إجمالي_جبوس_بير_نود": "clusterscope.cluster_info.UnifiedInfo.get_total_gpus_per_node",
    "كلوستيرسكوب_كلوستير_معلومات_ونيفيد_معلومات_جلب_تاسك_ريساورك_ريكويريمينتس": "clusterscope.cluster_info.UnifiedInfo.get_task_resource_requirements",
    "كلوستيرسكوب_كلوستير_معلومات_ونيفيد_معلومات_جلب_تمب_دير": "clusterscope.cluster_info.UnifiedInfo.get_tmp_dir",
    "كلوستيرسكوب_كلوستير_معلومات_ونيفيد_معلومات_جلب_جبو_جينيراتيون_اند_عدد": "clusterscope.cluster_info.UnifiedInfo.get_gpu_generation_and_count",
    "كلوستيرسكوب_كلوستير_معلومات_ونيفيد_معلومات_جلب_سلورم_فيرسيون": "clusterscope.cluster_info.UnifiedInfo.get_slurm_version",
    "كلوستيرسكوب_كلوستير_معلومات_ونيفيد_معلومات_جلب_كبوس_بير_نود": "clusterscope.cluster_info.UnifiedInfo.get_cpus_per_node",
    "كلوستيرسكوب_كلوستير_معلومات_ونيفيد_معلومات_جلب_كلوستير_اسم": "clusterscope.cluster_info.UnifiedInfo.get_cluster_name",
    "كلوستيرسكوب_كلوستير_معلومات_ونيفيد_معلومات_جلب_ميم_بير_نود_MB": "clusterscope.cluster_info.UnifiedInfo.get_mem_per_node_MB",
    "كلوستيرسكوب_كلوستير_معلومات_ونيفيد_معلومات_يملك_جبو_نوع": "clusterscope.cluster_info.UnifiedInfo.has_gpu_type",
    "كلوستيرسكوب_كلي_فورمات_قاموس": "clusterscope.cli.format_dict",
    "كلوستيرسكوب_كلي_مين": "clusterscope.cli.main",
    "كلوستيرسكوب_ليب_جلب_تمب_دير": "clusterscope.lib.get_tmp_dir",
    "كلوستيرسكوب_ليب_جلب_جوب": "clusterscope.lib.get_job",
    "كلوستيرسكوب_ليب_جلب_ونيفيد_معلومات": "clusterscope.lib.get_unified_info",
    "كلوستيرسكوب_ليب_جوب_جين_تاسك_سلورم": "clusterscope.lib.job_gen_task_slurm",
    "كلوستيرسكوب_ليب_سلورم_فيرسيون": "clusterscope.lib.slurm_version",
    "كلوستيرسكوب_ليب_كبوس": "clusterscope.lib.cpus",
    "كلوستيرسكوب_ليب_كلوستير": "clusterscope.lib.cluster",
    "كلوستيرسكوب_ليب_لوكال_نود_جبو_جينيراتيون_اند_عدد": "clusterscope.lib.local_node_gpu_generation_and_count",
    "كلوستيرسكوب_ليب_ميم": "clusterscope.lib.mem",
}

CLUSTERSCOPE_CONSTS = {
    "كلوستيرسكوب_جوب_معلومات_MAX_ماستير_PORT": "clusterscope.job_info.MAX_MASTER_PORT",
    "كلوستيرسكوب_جوب_معلومات_MIN_ماستير_PORT": "clusterscope.job_info.MIN_MASTER_PORT",
    "كلوستيرسكوب_ذاكرة_مؤقتة_CACHE_PATH": "clusterscope.cache.CACHE_PATH",
}

IMPORT_MODULES = ['clusterscope', 'clusterscope.cache', 'clusterscope.cli', 'clusterscope.cluster_info', 'clusterscope.job_info', 'clusterscope.lib', 'clusterscope.parser', 'clusterscope.shell', 'clusterscope.validate']
IMPORT_CHECK = r"(?<![\w.])(?:clusterscope)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CLUSTERSCOPE_HELP = [
    "# clusterscope - مكتبة clusterscope للغة APL",
]

_CLUSTERSCOPE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _clusterscope_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CLUSTERSCOPE_CONSTS:
        return CLUSTERSCOPE_CONSTS[word]
    if word in CLUSTERSCOPE_FUNCS:
        return CLUSTERSCOPE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CLUSTERSCOPE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CLUSTERSCOPE_TOKEN.sub(_clusterscope_replace, text)
