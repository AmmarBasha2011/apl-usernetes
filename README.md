Last updated: 2026-12-08

# مكتبة usernetes للغة APL

مكتبة usernetes للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `usernetes`.

## التثبيت

```
عمار مكتبة تحميل usernetes
```

أو من داخل مشروعك:

```apl
استورد usernetes
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `usernetes`، فلازم تكون متسطبة:

```
pip install usernetes
```

## الكلمات اللي بتضيفها

**62 عنصراً عربياً** (الدوال: 55، الثوابت: 7).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `وسيرنيتيس_إعداد_إعداد_كومبوس_إعداد` | `usernetes.config.config.ComposeConfig` | دالة |
| `وسيرنيتيس_إعداد_إعداد_كومبوس_إعداد_تشيك` | `usernetes.config.config.ComposeConfig.check` | دالة |
| `وسيرنيتيس_إعداد_إعداد_كومبوس_إعداد_ضبط_بويلد_ينفيرونمينت` | `usernetes.config.config.ComposeConfig.set_build_environment` | دالة |
| `وسيرنيتيس_إعداد_إعداد_كومبوس_إعداد_كوستوم_ينفارس` | `usernetes.config.config.ComposeConfig.custom_envars` | دالة |
| `وسيرنيتيس_رونير_وسيرنيتيس_رونير` | `usernetes.runner.UsernetesRunner` | دالة |
| `وسيرنيتيس_رونير_وسيرنيتيس_رونير_إيقاف` | `usernetes.runner.UsernetesRunner.stop` | دالة |
| `وسيرنيتيس_رونير_وسيرنيتيس_رونير_احذف` | `usernetes.runner.UsernetesRunner.remove` | دالة |
| `وسيرنيتيس_رونير_وسيرنيتيس_رونير_احذف_نيتورك` | `usernetes.runner.UsernetesRunner.remove_network` | دالة |
| `وسيرنيتيس_رونير_وسيرنيتيس_رونير_احذف_يماج` | `usernetes.runner.UsernetesRunner.remove_image` | دالة |
| `وسيرنيتيس_رونير_وسيرنيتيس_رونير_اربط_كوماند` | `usernetes.runner.UsernetesRunner.join_command` | دالة |
| `وسيرنيتيس_رونير_وسيرنيتيس_رونير_انتظار_فور_كونترول_بلان` | `usernetes.runner.UsernetesRunner.wait_for_control_plane` | دالة |
| `وسيرنيتيس_رونير_وسيرنيتيس_رونير_انتظار_فور_وركيرس` | `usernetes.runner.UsernetesRunner.wait_for_workers` | دالة |
| `وسيرنيتيس_رونير_وسيرنيتيس_رونير_بدء_كونترول_بلان` | `usernetes.runner.UsernetesRunner.start_control_plane` | دالة |
| `وسيرنيتيس_رونير_وسيرنيتيس_رونير_بدء_وركير` | `usernetes.runner.UsernetesRunner.start_worker` | دالة |
| `وسيرنيتيس_رونير_وسيرنيتيس_رونير_بريبار_وركير_ذاكرة_مؤقتة` | `usernetes.runner.UsernetesRunner.prepare_worker_cache` | دالة |
| `وسيرنيتيس_رونير_وسيرنيتيس_رونير_تزامن_يكستيرنال_يب` | `usernetes.runner.UsernetesRunner.sync_external_ip` | دالة |
| `وسيرنيتيس_رونير_وسيرنيتيس_رونير_جلب_بودس` | `usernetes.runner.UsernetesRunner.get_pods` | دالة |
| `وسيرنيتيس_رونير_وسيرنيتيس_رونير_دون` | `usernetes.runner.UsernetesRunner.down` | دالة |
| `وسيرنيتيس_رونير_وسيرنيتيس_رونير_ديبوج` | `usernetes.runner.UsernetesRunner.debug` | دالة |
| `وسيرنيتيس_رونير_وسيرنيتيس_رونير_شغّل_كوماند` | `usernetes.runner.UsernetesRunner.run_command` | دالة |
| `وسيرنيتيس_رونير_وسيرنيتيس_رونير_شيل` | `usernetes.runner.UsernetesRunner.shell` | دالة |
| `وسيرنيتيس_رونير_وسيرنيتيس_رونير_ضبط_وركدير` | `usernetes.runner.UsernetesRunner.set_workdir` | دالة |
| `وسيرنيتيس_رونير_وسيرنيتيس_رونير_كلين` | `usernetes.runner.UsernetesRunner.clean` | دالة |
| `وسيرنيتيس_رونير_وسيرنيتيس_رونير_كلينوب_نود` | `usernetes.runner.UsernetesRunner.cleanup_node` | دالة |
| `وسيرنيتيس_رونير_وسيرنيتيس_رونير_كوبيدم_اربط` | `usernetes.runner.UsernetesRunner.kubeadm_join` | دالة |
| `وسيرنيتيس_رونير_وسيرنيتيس_رونير_كوبيدم_ريسيت` | `usernetes.runner.UsernetesRunner.kubeadm_reset` | دالة |
| `وسيرنيتيس_رونير_وسيرنيتيس_رونير_كوبيدم_ينيت` | `usernetes.runner.UsernetesRunner.kubeadm_init` | دالة |
| `وسيرنيتيس_رونير_وسيرنيتيس_رونير_لوجس` | `usernetes.runner.UsernetesRunner.logs` | دالة |
| `وسيرنيتيس_رونير_وسيرنيتيس_رونير_وب` | `usernetes.runner.UsernetesRunner.up` | دالة |
| `وسيرنيتيس_رونير_وسيرنيتيس_رونير_ينستال_فلانيل` | `usernetes.runner.UsernetesRunner.install_flannel` | دالة |
| `وسيرنيتيس_رونير_وسيرنيتيس_رونير_ينسور_كوبيكونفيج` | `usernetes.runner.UsernetesRunner.ensure_kubeconfig` | دالة |
| `وسيرنيتيس_كلي_انتظار_مين` | `usernetes.cli.wait.main` | دالة |
| `وسيرنيتيس_كلي_بدء_مين` | `usernetes.cli.start.main` | دالة |
| `وسيرنيتيس_كلي_جلب_بارسير` | `usernetes.cli.get_parser` | دالة |
| `وسيرنيتيس_كلي_دون_مين` | `usernetes.cli.down.main` | دالة |
| `وسيرنيتيس_كلي_شغّل_وسيرنيتيس` | `usernetes.cli.run_usernetes` | دالة |
| `وسيرنيتيس_كلي_كلين_مين` | `usernetes.cli.clean.main` | دالة |
| `وسيرنيتيس_كلي_ينفيرونمينت_اتر_مين` | `usernetes.cli.environment.attr_main` | دالة |
| `وسيرنيتيس_كلي_ينفيرونمينت_اتريبوتيس` | `usernetes.cli.environment.attributes` | دالة |
| `وسيرنيتيس_كلي_ينفيرونمينت_ينف_مين` | `usernetes.cli.environment.env_main` | دالة |
| `وسيرنيتيس_لوجير_جينيرات_جوب_نامير` | `usernetes.logger.generate.JobNamer` | دالة |
| `وسيرنيتيس_لوجير_جينيرات_جوب_نامير_جينيرات` | `usernetes.logger.generate.JobNamer.generate` | دالة |
| `وسيرنيتيس_لوجير_جينيرات_جينيرات_اسم` | `usernetes.logger.generate.generate_name` | دالة |
| `وسيرنيتيس_وتيلس_اقرأ_جسون` | `usernetes.utils.read_json` | دالة |
| `وسيرنيتيس_وتيلس_اقرأ_ملف` | `usernetes.utils.read_file` | دالة |
| `وسيرنيتيس_وتيلس_اقرأ_يامل` | `usernetes.utils.read_yaml` | دالة |
| `وسيرنيتيس_وتيلس_اكتب_ملف` | `usernetes.utils.write_file` | دالة |
| `وسيرنيتيس_وتيلس_اكتب_يامل` | `usernetes.utils.write_yaml` | دالة |
| `وسيرنيتيس_وتيلس_جلب_تمبدير` | `usernetes.utils.get_tmpdir` | دالة |
| `وسيرنيتيس_وتيلس_جلب_تمبفيل` | `usernetes.utils.get_tmpfile` | دالة |
| `وسيرنيتيس_وتيلس_ريكورسيف_جد` | `usernetes.utils.recursive_find` | دالة |
| `وسيرنيتيس_وتيلس_شغّل_كوماند` | `usernetes.utils.run_command` | دالة |
| `وسيرنيتيس_وتيلس_وركدير` | `usernetes.utils.workdir` | دالة |
| `وسيرنيتيس_ينستانك_جلب_جوبيد` | `usernetes.instance.get_jobid` | دالة |
| `وسيرنيتيس_ينستانك_ينستانك_اتريبوتيس` | `usernetes.instance.InstanceAttributes` | دالة |
| `وسيرنيتيس_فيرسيون_NAME` | `usernetes.version.NAME` | ثابت |
| `وسيرنيتيس_فيرسيون_اوثور` | `usernetes.version.AUTHOR` | ثابت |
| `وسيرنيتيس_فيرسيون_اوثور_EMAIL` | `usernetes.version.AUTHOR_EMAIL` | ثابت |
| `وسيرنيتيس_فيرسيون_باكاج_URL` | `usernetes.version.PACKAGE_URL` | ثابت |
| `وسيرنيتيس_فيرسيون_ديسكريبتيون` | `usernetes.version.DESCRIPTION` | ثابت |
| `وسيرنيتيس_فيرسيون_كيوردس` | `usernetes.version.KEYWORDS` | ثابت |
| `وسيرنيتيس_فيرسيون_ليسينس` | `usernetes.version.LICENSE` | ثابت |
