Last updated: 2026-12-07

# مكتبة clusterscope للغة APL

مكتبة clusterscope للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `clusterscope`.

## التثبيت

```
عمار مكتبة تحميل clusterscope
```

أو من داخل مشروعك:

```apl
استورد clusterscope
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `clusterscope`، فلازم تكون متسطبة:

```
pip install clusterscope
```

## الكلمات اللي بتضيفها

**80 عنصراً عربياً** (الدوال: 77، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كلوستيرسكوب_بارسير_بارس_ميموري_إلى_جب` | `clusterscope.parser.parse_memory_to_gb` | دالة |
| `كلوستيرسكوب_جوب_معلومات_جوب_معلومات` | `clusterscope.job_info.JobInfo` | دالة |
| `كلوستيرسكوب_جوب_معلومات_جوب_معلومات_جلب_جلوبال_رانك` | `clusterscope.job_info.JobInfo.get_global_rank` | دالة |
| `كلوستيرسكوب_جوب_معلومات_جوب_معلومات_جلب_جوب_اسم` | `clusterscope.job_info.JobInfo.get_job_name` | دالة |
| `كلوستيرسكوب_جوب_معلومات_جوب_معلومات_جلب_جوب_يد` | `clusterscope.job_info.JobInfo.get_job_id` | دالة |
| `كلوستيرسكوب_جوب_معلومات_جوب_معلومات_جلب_لوكال_رانك` | `clusterscope.job_info.JobInfo.get_local_rank` | دالة |
| `كلوستيرسكوب_جوب_معلومات_جوب_معلومات_جلب_ماستير_ادر` | `clusterscope.job_info.JobInfo.get_master_addr` | دالة |
| `كلوستيرسكوب_جوب_معلومات_جوب_معلومات_جلب_ماستير_بورت` | `clusterscope.job_info.JobInfo.get_master_port` | دالة |
| `كلوستيرسكوب_جوب_معلومات_جوب_معلومات_جلب_هل_رانك_زيرو` | `clusterscope.job_info.JobInfo.get_is_rank_zero` | دالة |
| `كلوستيرسكوب_جوب_معلومات_جوب_معلومات_جلب_ورلد_حجم` | `clusterscope.job_info.JobInfo.get_world_size` | دالة |
| `كلوستيرسكوب_جوب_معلومات_جوب_معلومات_ضبط_تورتش_ديستريبوتيد_ينف_فروم_سلورم` | `clusterscope.job_info.JobInfo.set_torch_distributed_env_from_slurm` | دالة |
| `كلوستيرسكوب_ذاكرة_مؤقتة_حمّل` | `clusterscope.cache.load` | دالة |
| `كلوستيرسكوب_ذاكرة_مؤقتة_ساف` | `clusterscope.cache.save` | دالة |
| `كلوستيرسكوب_ذاكرة_مؤقتة_فس_ذاكرة_مؤقتة` | `clusterscope.cache.fs_cache` | دالة |
| `كلوستيرسكوب_شيل_شغّل_كلي` | `clusterscope.shell.run_cli` | دالة |
| `كلوستيرسكوب_فاليدات_جوب_جين_تاسك_سلورم_فاليداتور` | `clusterscope.validate.job_gen_task_slurm_validator` | دالة |
| `كلوستيرسكوب_فاليدات_فاليدات_قسّم_يكسيستس` | `clusterscope.validate.validate_partition_exists` | دالة |
| `كلوستيرسكوب_كلوستير_معلومات_AWS_كلوستير_معلومات` | `clusterscope.cluster_info.AWSClusterInfo` | دالة |
| `كلوستيرسكوب_كلوستير_معلومات_AWS_كلوستير_معلومات_جلب_اوس_نكل_سيتينجس` | `clusterscope.cluster_info.AWSClusterInfo.get_aws_nccl_settings` | دالة |
| `كلوستيرسكوب_كلوستير_معلومات_AWS_كلوستير_معلومات_هل_اوس_كلوستير` | `clusterscope.cluster_info.AWSClusterInfo.is_aws_cluster` | دالة |
| `كلوستيرسكوب_كلوستير_معلومات_CPU_معلومات` | `clusterscope.cluster_info.CPUInfo` | دالة |
| `كلوستيرسكوب_كلوستير_معلومات_GPU_معلومات` | `clusterscope.cluster_info.GPUInfo` | دالة |
| `كلوستيرسكوب_كلوستير_معلومات_داروين_معلومات` | `clusterscope.cluster_info.DarwinInfo` | دالة |
| `كلوستيرسكوب_كلوستير_معلومات_داروين_معلومات_جلب_كبو_عدد` | `clusterscope.cluster_info.DarwinInfo.get_cpu_count` | دالة |
| `كلوستيرسكوب_كلوستير_معلومات_داروين_معلومات_جلب_ميم_MB` | `clusterscope.cluster_info.DarwinInfo.get_mem_MB` | دالة |
| `كلوستيرسكوب_كلوستير_معلومات_ريساورك_شاب` | `clusterscope.cluster_info.ResourceShape` | دالة |
| `كلوستيرسكوب_كلوستير_معلومات_ريساورك_شاب_إلى_جسون` | `clusterscope.cluster_info.ResourceShape.to_json` | دالة |
| `كلوستيرسكوب_كلوستير_معلومات_ريساورك_شاب_إلى_سباتش` | `clusterscope.cluster_info.ResourceShape.to_sbatch` | دالة |
| `كلوستيرسكوب_كلوستير_معلومات_ريساورك_شاب_إلى_سرون` | `clusterscope.cluster_info.ResourceShape.to_srun` | دالة |
| `كلوستيرسكوب_كلوستير_معلومات_ريساورك_شاب_إلى_سوبميتيت` | `clusterscope.cluster_info.ResourceShape.to_submitit` | دالة |
| `كلوستيرسكوب_كلوستير_معلومات_ريساورك_شاب_إلى_قاموس` | `clusterscope.cluster_info.ResourceShape.to_dict` | دالة |
| `كلوستيرسكوب_كلوستير_معلومات_سلورم_كلوستير_معلومات` | `clusterscope.cluster_info.SlurmClusterInfo` | دالة |
| `كلوستيرسكوب_كلوستير_معلومات_سلورم_كلوستير_معلومات_جلب_أقصى_جوب_ليفيتيم` | `clusterscope.cluster_info.SlurmClusterInfo.get_max_job_lifetime` | دالة |
| `كلوستيرسكوب_كلوستير_معلومات_سلورم_كلوستير_معلومات_جلب_تمب_دير` | `clusterscope.cluster_info.SlurmClusterInfo.get_tmp_dir` | دالة |
| `كلوستيرسكوب_كلوستير_معلومات_سلورم_كلوستير_معلومات_جلب_جبو_جينيراتيون_اند_عدد` | `clusterscope.cluster_info.SlurmClusterInfo.get_gpu_generation_and_count` | دالة |
| `كلوستيرسكوب_كلوستير_معلومات_سلورم_كلوستير_معلومات_جلب_جبو_جينيراتيونس` | `clusterscope.cluster_info.SlurmClusterInfo.get_gpu_generations` | دالة |
| `كلوستيرسكوب_كلوستير_معلومات_سلورم_كلوستير_معلومات_جلب_سلورم_فيرسيون` | `clusterscope.cluster_info.SlurmClusterInfo.get_slurm_version` | دالة |
| `كلوستيرسكوب_كلوستير_معلومات_سلورم_كلوستير_معلومات_جلب_كبوس_بير_نود` | `clusterscope.cluster_info.SlurmClusterInfo.get_cpus_per_node` | دالة |
| `كلوستيرسكوب_كلوستير_معلومات_سلورم_كلوستير_معلومات_جلب_كلوستير_اسم` | `clusterscope.cluster_info.SlurmClusterInfo.get_cluster_name` | دالة |
| `كلوستيرسكوب_كلوستير_معلومات_سلورم_كلوستير_معلومات_جلب_ميم_بير_نود_MB` | `clusterscope.cluster_info.SlurmClusterInfo.get_mem_per_node_MB` | دالة |
| `كلوستيرسكوب_كلوستير_معلومات_سلورم_كلوستير_معلومات_فيريفي_سلورم_افيلابل` | `clusterscope.cluster_info.SlurmClusterInfo.verify_slurm_available` | دالة |
| `كلوستيرسكوب_كلوستير_معلومات_سلورم_كلوستير_معلومات_يملك_جبو_نوع` | `clusterscope.cluster_info.SlurmClusterInfo.has_gpu_type` | دالة |
| `كلوستيرسكوب_كلوستير_معلومات_لوكال_نود_معلومات` | `clusterscope.cluster_info.LocalNodeInfo` | دالة |
| `كلوستيرسكوب_كلوستير_معلومات_لوكال_نود_معلومات_جلب_امد_جبو_معلومات` | `clusterscope.cluster_info.LocalNodeInfo.get_amd_gpu_info` | دالة |
| `كلوستيرسكوب_كلوستير_معلومات_لوكال_نود_معلومات_جلب_تمب_دير` | `clusterscope.cluster_info.LocalNodeInfo.get_tmp_dir` | دالة |
| `كلوستيرسكوب_كلوستير_معلومات_لوكال_نود_معلومات_جلب_جبو_جينيراتيون_اند_عدد` | `clusterscope.cluster_info.LocalNodeInfo.get_gpu_generation_and_count` | دالة |
| `كلوستيرسكوب_كلوستير_معلومات_لوكال_نود_معلومات_جلب_كبو_عدد` | `clusterscope.cluster_info.LocalNodeInfo.get_cpu_count` | دالة |
| `كلوستيرسكوب_كلوستير_معلومات_لوكال_نود_معلومات_جلب_ميم_MB` | `clusterscope.cluster_info.LocalNodeInfo.get_mem_MB` | دالة |
| `كلوستيرسكوب_كلوستير_معلومات_لوكال_نود_معلومات_جلب_نفيديا_جبو_معلومات` | `clusterscope.cluster_info.LocalNodeInfo.get_nvidia_gpu_info` | دالة |
| `كلوستيرسكوب_كلوستير_معلومات_لوكال_نود_معلومات_يملك_امد_جبوس` | `clusterscope.cluster_info.LocalNodeInfo.has_amd_gpus` | دالة |
| `كلوستيرسكوب_كلوستير_معلومات_لوكال_نود_معلومات_يملك_جبو_نوع` | `clusterscope.cluster_info.LocalNodeInfo.has_gpu_type` | دالة |
| `كلوستيرسكوب_كلوستير_معلومات_لوكال_نود_معلومات_يملك_نفيديا_جبوس` | `clusterscope.cluster_info.LocalNodeInfo.has_nvidia_gpus` | دالة |
| `كلوستيرسكوب_كلوستير_معلومات_لينوكس_معلومات` | `clusterscope.cluster_info.LinuxInfo` | دالة |
| `كلوستيرسكوب_كلوستير_معلومات_لينوكس_معلومات_جلب_كبو_عدد` | `clusterscope.cluster_info.LinuxInfo.get_cpu_count` | دالة |
| `كلوستيرسكوب_كلوستير_معلومات_لينوكس_معلومات_جلب_ميم_MB` | `clusterscope.cluster_info.LinuxInfo.get_mem_MB` | دالة |
| `كلوستيرسكوب_كلوستير_معلومات_ميم_معلومات` | `clusterscope.cluster_info.MemInfo` | دالة |
| `كلوستيرسكوب_كلوستير_معلومات_ونيفيد_معلومات` | `clusterscope.cluster_info.UnifiedInfo` | دالة |
| `كلوستيرسكوب_كلوستير_معلومات_ونيفيد_معلومات_جلب_إجمالي_جبوس_بير_نود` | `clusterscope.cluster_info.UnifiedInfo.get_total_gpus_per_node` | دالة |
| `كلوستيرسكوب_كلوستير_معلومات_ونيفيد_معلومات_جلب_تاسك_ريساورك_ريكويريمينتس` | `clusterscope.cluster_info.UnifiedInfo.get_task_resource_requirements` | دالة |
| `كلوستيرسكوب_كلوستير_معلومات_ونيفيد_معلومات_جلب_تمب_دير` | `clusterscope.cluster_info.UnifiedInfo.get_tmp_dir` | دالة |
| `كلوستيرسكوب_كلوستير_معلومات_ونيفيد_معلومات_جلب_جبو_جينيراتيون_اند_عدد` | `clusterscope.cluster_info.UnifiedInfo.get_gpu_generation_and_count` | دالة |
| `كلوستيرسكوب_كلوستير_معلومات_ونيفيد_معلومات_جلب_سلورم_فيرسيون` | `clusterscope.cluster_info.UnifiedInfo.get_slurm_version` | دالة |
| `كلوستيرسكوب_كلوستير_معلومات_ونيفيد_معلومات_جلب_كبوس_بير_نود` | `clusterscope.cluster_info.UnifiedInfo.get_cpus_per_node` | دالة |
| `كلوستيرسكوب_كلوستير_معلومات_ونيفيد_معلومات_جلب_كلوستير_اسم` | `clusterscope.cluster_info.UnifiedInfo.get_cluster_name` | دالة |
| `كلوستيرسكوب_كلوستير_معلومات_ونيفيد_معلومات_جلب_ميم_بير_نود_MB` | `clusterscope.cluster_info.UnifiedInfo.get_mem_per_node_MB` | دالة |
| `كلوستيرسكوب_كلوستير_معلومات_ونيفيد_معلومات_يملك_جبو_نوع` | `clusterscope.cluster_info.UnifiedInfo.has_gpu_type` | دالة |
| `كلوستيرسكوب_كلي_فورمات_قاموس` | `clusterscope.cli.format_dict` | دالة |
| `كلوستيرسكوب_كلي_مين` | `clusterscope.cli.main` | دالة |
| `كلوستيرسكوب_ليب_جلب_تمب_دير` | `clusterscope.lib.get_tmp_dir` | دالة |
| `كلوستيرسكوب_ليب_جلب_جوب` | `clusterscope.lib.get_job` | دالة |
| `كلوستيرسكوب_ليب_جلب_ونيفيد_معلومات` | `clusterscope.lib.get_unified_info` | دالة |
| `كلوستيرسكوب_ليب_جوب_جين_تاسك_سلورم` | `clusterscope.lib.job_gen_task_slurm` | دالة |
| `كلوستيرسكوب_ليب_سلورم_فيرسيون` | `clusterscope.lib.slurm_version` | دالة |
| `كلوستيرسكوب_ليب_كبوس` | `clusterscope.lib.cpus` | دالة |
| `كلوستيرسكوب_ليب_كلوستير` | `clusterscope.lib.cluster` | دالة |
| `كلوستيرسكوب_ليب_لوكال_نود_جبو_جينيراتيون_اند_عدد` | `clusterscope.lib.local_node_gpu_generation_and_count` | دالة |
| `كلوستيرسكوب_ليب_ميم` | `clusterscope.lib.mem` | دالة |
| `كلوستيرسكوب_جوب_معلومات_MAX_ماستير_PORT` | `clusterscope.job_info.MAX_MASTER_PORT` | ثابت |
| `كلوستيرسكوب_جوب_معلومات_MIN_ماستير_PORT` | `clusterscope.job_info.MIN_MASTER_PORT` | ثابت |
| `كلوستيرسكوب_ذاكرة_مؤقتة_CACHE_PATH` | `clusterscope.cache.CACHE_PATH` | ثابت |
