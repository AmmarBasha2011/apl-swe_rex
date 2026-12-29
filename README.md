Last updated: 2026-12-04

# مكتبة swe_rex للغة APL

مكتبة swerex للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `swerex`.

## التثبيت

```
عمار مكتبة تحميل swe_rex
```

أو من داخل مشروعك:

```apl
استورد swerex
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `swerex`، فلازم تكون متسطبة:

```
pip install swe-rex
```

## الكلمات اللي بتضيفها

**202 عنصراً عربياً** (الدوال: 193، الثوابت: 9).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سويريكس_ديبلويمينت_إعداد_جلب_ديبلويمينت` | `swerex.deployment.config.get_deployment` | دالة |
| `سويريكس_ديبلويمينت_إعداد_دوكير_ديبلويمينت_إعداد` | `swerex.deployment.config.DockerDeploymentConfig` | دالة |
| `سويريكس_ديبلويمينت_إعداد_دوكير_ديبلويمينت_إعداد_جلب_ديبلويمينت` | `swerex.deployment.config.DockerDeploymentConfig.get_deployment` | دالة |
| `سويريكس_ديبلويمينت_إعداد_دوكير_ديبلويمينت_إعداد_فاليدات_بلاتفورم_ارجس` | `swerex.deployment.config.DockerDeploymentConfig.validate_platform_args` | دالة |
| `سويريكس_ديبلويمينت_إعداد_دومي_ديبلويمينت_إعداد` | `swerex.deployment.config.DummyDeploymentConfig` | دالة |
| `سويريكس_ديبلويمينت_إعداد_دومي_ديبلويمينت_إعداد_جلب_ديبلويمينت` | `swerex.deployment.config.DummyDeploymentConfig.get_deployment` | دالة |
| `سويريكس_ديبلويمينت_إعداد_ديتونا_ديبلويمينت_إعداد` | `swerex.deployment.config.DaytonaDeploymentConfig` | دالة |
| `سويريكس_ديبلويمينت_إعداد_ديتونا_ديبلويمينت_إعداد_جلب_ديبلويمينت` | `swerex.deployment.config.DaytonaDeploymentConfig.get_deployment` | دالة |
| `سويريكس_ديبلويمينت_إعداد_ريموت_ديبلويمينت_إعداد` | `swerex.deployment.config.RemoteDeploymentConfig` | دالة |
| `سويريكس_ديبلويمينت_إعداد_ريموت_ديبلويمينت_إعداد_جلب_ديبلويمينت` | `swerex.deployment.config.RemoteDeploymentConfig.get_deployment` | دالة |
| `سويريكس_ديبلويمينت_إعداد_فارجات_ديبلويمينت_إعداد` | `swerex.deployment.config.FargateDeploymentConfig` | دالة |
| `سويريكس_ديبلويمينت_إعداد_فارجات_ديبلويمينت_إعداد_جلب_ديبلويمينت` | `swerex.deployment.config.FargateDeploymentConfig.get_deployment` | دالة |
| `سويريكس_ديبلويمينت_إعداد_لوكال_ديبلويمينت_إعداد` | `swerex.deployment.config.LocalDeploymentConfig` | دالة |
| `سويريكس_ديبلويمينت_إعداد_لوكال_ديبلويمينت_إعداد_جلب_ديبلويمينت` | `swerex.deployment.config.LocalDeploymentConfig.get_deployment` | دالة |
| `سويريكس_ديبلويمينت_إعداد_مودال_ديبلويمينت_إعداد` | `swerex.deployment.config.ModalDeploymentConfig` | دالة |
| `سويريكس_ديبلويمينت_إعداد_مودال_ديبلويمينت_إعداد_جلب_ديبلويمينت` | `swerex.deployment.config.ModalDeploymentConfig.get_deployment` | دالة |
| `سويريكس_ديبلويمينت_دوكير_دوكير_ديبلويمينت` | `swerex.deployment.docker.DockerDeployment` | دالة |
| `سويريكس_ديبلويمينت_دوكير_دوكير_ديبلويمينت_أضف_هوك` | `swerex.deployment.docker.DockerDeployment.add_hook` | دالة |
| `سويريكس_ديبلويمينت_دوكير_دوكير_ديبلويمينت_إيقاف` | `swerex.deployment.docker.DockerDeployment.stop` | دالة |
| `سويريكس_ديبلويمينت_دوكير_دوكير_ديبلويمينت_بدء` | `swerex.deployment.docker.DockerDeployment.start` | دالة |
| `سويريكس_ديبلويمينت_دوكير_دوكير_ديبلويمينت_فروم_إعداد` | `swerex.deployment.docker.DockerDeployment.from_config` | دالة |
| `سويريكس_ديبلويمينت_دوكير_دوكير_ديبلويمينت_هل_اليف` | `swerex.deployment.docker.DockerDeployment.is_alive` | دالة |
| `سويريكس_ديبلويمينت_دومي_دومي_ديبلويمينت` | `swerex.deployment.dummy.DummyDeployment` | دالة |
| `سويريكس_ديبلويمينت_دومي_دومي_ديبلويمينت_أضف_هوك` | `swerex.deployment.dummy.DummyDeployment.add_hook` | دالة |
| `سويريكس_ديبلويمينت_دومي_دومي_ديبلويمينت_إيقاف` | `swerex.deployment.dummy.DummyDeployment.stop` | دالة |
| `سويريكس_ديبلويمينت_دومي_دومي_ديبلويمينت_بدء` | `swerex.deployment.dummy.DummyDeployment.start` | دالة |
| `سويريكس_ديبلويمينت_دومي_دومي_ديبلويمينت_فروم_إعداد` | `swerex.deployment.dummy.DummyDeployment.from_config` | دالة |
| `سويريكس_ديبلويمينت_دومي_دومي_ديبلويمينت_هل_اليف` | `swerex.deployment.dummy.DummyDeployment.is_alive` | دالة |
| `سويريكس_ديبلويمينت_ريموت_ريموت_ديبلويمينت` | `swerex.deployment.remote.RemoteDeployment` | دالة |
| `سويريكس_ديبلويمينت_ريموت_ريموت_ديبلويمينت_أضف_هوك` | `swerex.deployment.remote.RemoteDeployment.add_hook` | دالة |
| `سويريكس_ديبلويمينت_ريموت_ريموت_ديبلويمينت_إيقاف` | `swerex.deployment.remote.RemoteDeployment.stop` | دالة |
| `سويريكس_ديبلويمينت_ريموت_ريموت_ديبلويمينت_بدء` | `swerex.deployment.remote.RemoteDeployment.start` | دالة |
| `سويريكس_ديبلويمينت_ريموت_ريموت_ديبلويمينت_فروم_إعداد` | `swerex.deployment.remote.RemoteDeployment.from_config` | دالة |
| `سويريكس_ديبلويمينت_ريموت_ريموت_ديبلويمينت_هل_اليف` | `swerex.deployment.remote.RemoteDeployment.is_alive` | دالة |
| `سويريكس_ديبلويمينت_فارجات_فارجات_ديبلويمينت` | `swerex.deployment.fargate.FargateDeployment` | دالة |
| `سويريكس_ديبلويمينت_فارجات_فارجات_ديبلويمينت_أضف_هوك` | `swerex.deployment.fargate.FargateDeployment.add_hook` | دالة |
| `سويريكس_ديبلويمينت_فارجات_فارجات_ديبلويمينت_إيقاف` | `swerex.deployment.fargate.FargateDeployment.stop` | دالة |
| `سويريكس_ديبلويمينت_فارجات_فارجات_ديبلويمينت_بدء` | `swerex.deployment.fargate.FargateDeployment.start` | دالة |
| `سويريكس_ديبلويمينت_فارجات_فارجات_ديبلويمينت_فروم_إعداد` | `swerex.deployment.fargate.FargateDeployment.from_config` | دالة |
| `سويريكس_ديبلويمينت_فارجات_فارجات_ديبلويمينت_هل_اليف` | `swerex.deployment.fargate.FargateDeployment.is_alive` | دالة |
| `سويريكس_ديبلويمينت_لوكال_لوكال_ديبلويمينت` | `swerex.deployment.local.LocalDeployment` | دالة |
| `سويريكس_ديبلويمينت_لوكال_لوكال_ديبلويمينت_أضف_هوك` | `swerex.deployment.local.LocalDeployment.add_hook` | دالة |
| `سويريكس_ديبلويمينت_لوكال_لوكال_ديبلويمينت_إيقاف` | `swerex.deployment.local.LocalDeployment.stop` | دالة |
| `سويريكس_ديبلويمينت_لوكال_لوكال_ديبلويمينت_بدء` | `swerex.deployment.local.LocalDeployment.start` | دالة |
| `سويريكس_ديبلويمينت_لوكال_لوكال_ديبلويمينت_فروم_إعداد` | `swerex.deployment.local.LocalDeployment.from_config` | دالة |
| `سويريكس_ديبلويمينت_لوكال_لوكال_ديبلويمينت_هل_اليف` | `swerex.deployment.local.LocalDeployment.is_alive` | دالة |
| `سويريكس_ديبلويمينت_مجرد_مجرد_ديبلويمينت` | `swerex.deployment.abstract.AbstractDeployment` | دالة |
| `سويريكس_ديبلويمينت_مجرد_مجرد_ديبلويمينت_أضف_هوك` | `swerex.deployment.abstract.AbstractDeployment.add_hook` | دالة |
| `سويريكس_ديبلويمينت_مجرد_مجرد_ديبلويمينت_إيقاف` | `swerex.deployment.abstract.AbstractDeployment.stop` | دالة |
| `سويريكس_ديبلويمينت_مجرد_مجرد_ديبلويمينت_بدء` | `swerex.deployment.abstract.AbstractDeployment.start` | دالة |
| `سويريكس_ديبلويمينت_مجرد_مجرد_ديبلويمينت_هل_اليف` | `swerex.deployment.abstract.AbstractDeployment.is_alive` | دالة |
| `سويريكس_ديبلويمينت_مودال_مودال_ديبلويمينت` | `swerex.deployment.modal.ModalDeployment` | دالة |
| `سويريكس_ديبلويمينت_مودال_مودال_ديبلويمينت_أضف_هوك` | `swerex.deployment.modal.ModalDeployment.add_hook` | دالة |
| `سويريكس_ديبلويمينت_مودال_مودال_ديبلويمينت_إيقاف` | `swerex.deployment.modal.ModalDeployment.stop` | دالة |
| `سويريكس_ديبلويمينت_مودال_مودال_ديبلويمينت_بدء` | `swerex.deployment.modal.ModalDeployment.start` | دالة |
| `سويريكس_ديبلويمينت_مودال_مودال_ديبلويمينت_جلب_مودال_سجل_ورل` | `swerex.deployment.modal.ModalDeployment.get_modal_log_url` | دالة |
| `سويريكس_ديبلويمينت_مودال_مودال_ديبلويمينت_فروم_إعداد` | `swerex.deployment.modal.ModalDeployment.from_config` | دالة |
| `سويريكس_ديبلويمينت_مودال_مودال_ديبلويمينت_هل_اليف` | `swerex.deployment.modal.ModalDeployment.is_alive` | دالة |
| `سويريكس_ديبلويمينت_هوكس_ستاتوس_ضبط_ستاتوس_ديبلويمينت_هوك` | `swerex.deployment.hooks.status.SetStatusDeploymentHook` | دالة |
| `سويريكس_ديبلويمينت_هوكس_ستاتوس_ضبط_ستاتوس_ديبلويمينت_هوك_عند_كوستوم_ستيب` | `swerex.deployment.hooks.status.SetStatusDeploymentHook.on_custom_step` | دالة |
| `سويريكس_ديبلويمينت_هوكس_مجرد_ديبلويمينت_هوك` | `swerex.deployment.hooks.abstract.DeploymentHook` | دالة |
| `سويريكس_ديبلويمينت_هوكس_مجرد_ديبلويمينت_هوك_عند_كوستوم_ستيب` | `swerex.deployment.hooks.abstract.DeploymentHook.on_custom_step` | دالة |
| `سويريكس_ديبلويمينت_هوكس_مجرد_كومبينيد_ديبلويمينت_هوك` | `swerex.deployment.hooks.abstract.CombinedDeploymentHook` | دالة |
| `سويريكس_ديبلويمينت_هوكس_مجرد_كومبينيد_ديبلويمينت_هوك_أضف_هوك` | `swerex.deployment.hooks.abstract.CombinedDeploymentHook.add_hook` | دالة |
| `سويريكس_ديبلويمينت_هوكس_مجرد_كومبينيد_ديبلويمينت_هوك_عند_كوستوم_ستيب` | `swerex.deployment.hooks.abstract.CombinedDeploymentHook.on_custom_step` | دالة |
| `سويريكس_رونتيم_إعداد_جلب_رونتيم` | `swerex.runtime.config.get_runtime` | دالة |
| `سويريكس_رونتيم_إعداد_دومي_رونتيم_إعداد` | `swerex.runtime.config.DummyRuntimeConfig` | دالة |
| `سويريكس_رونتيم_إعداد_دومي_رونتيم_إعداد_جلب_رونتيم` | `swerex.runtime.config.DummyRuntimeConfig.get_runtime` | دالة |
| `سويريكس_رونتيم_إعداد_ريموت_رونتيم_إعداد` | `swerex.runtime.config.RemoteRuntimeConfig` | دالة |
| `سويريكس_رونتيم_إعداد_ريموت_رونتيم_إعداد_جلب_رونتيم` | `swerex.runtime.config.RemoteRuntimeConfig.get_runtime` | دالة |
| `سويريكس_رونتيم_إعداد_لوكال_رونتيم_إعداد` | `swerex.runtime.config.LocalRuntimeConfig` | دالة |
| `سويريكس_رونتيم_إعداد_لوكال_رونتيم_إعداد_جلب_رونتيم` | `swerex.runtime.config.LocalRuntimeConfig.get_runtime` | دالة |
| `سويريكس_رونتيم_دومي_دومي_رونتيم` | `swerex.runtime.dummy.DummyRuntime` | دالة |
| `سويريكس_رونتيم_دومي_دومي_رونتيم_أغلق` | `swerex.runtime.dummy.DummyRuntime.close` | دالة |
| `سويريكس_رونتيم_دومي_دومي_رونتيم_أغلق_سيسيون` | `swerex.runtime.dummy.DummyRuntime.close_session` | دالة |
| `سويريكس_رونتيم_دومي_دومي_رونتيم_إنشاء_سيسيون` | `swerex.runtime.dummy.DummyRuntime.create_session` | دالة |
| `سويريكس_رونتيم_دومي_دومي_رونتيم_اقرأ_ملف` | `swerex.runtime.dummy.DummyRuntime.read_file` | دالة |
| `سويريكس_رونتيم_دومي_دومي_رونتيم_اكتب_ملف` | `swerex.runtime.dummy.DummyRuntime.write_file` | دالة |
| `سويريكس_رونتيم_دومي_دومي_رونتيم_شغّل_ين_سيسيون` | `swerex.runtime.dummy.DummyRuntime.run_in_session` | دالة |
| `سويريكس_رونتيم_دومي_دومي_رونتيم_فروم_إعداد` | `swerex.runtime.dummy.DummyRuntime.from_config` | دالة |
| `سويريكس_رونتيم_دومي_دومي_رونتيم_هل_اليف` | `swerex.runtime.dummy.DummyRuntime.is_alive` | دالة |
| `سويريكس_رونتيم_دومي_دومي_رونتيم_وبلود` | `swerex.runtime.dummy.DummyRuntime.upload` | دالة |
| `سويريكس_رونتيم_دومي_دومي_رونتيم_يكسيكوت` | `swerex.runtime.dummy.DummyRuntime.execute` | دالة |
| `سويريكس_رونتيم_ريموت_ريموت_رونتيم` | `swerex.runtime.remote.RemoteRuntime` | دالة |
| `سويريكس_رونتيم_ريموت_ريموت_رونتيم_أغلق` | `swerex.runtime.remote.RemoteRuntime.close` | دالة |
| `سويريكس_رونتيم_ريموت_ريموت_رونتيم_أغلق_سيسيون` | `swerex.runtime.remote.RemoteRuntime.close_session` | دالة |
| `سويريكس_رونتيم_ريموت_ريموت_رونتيم_إنشاء_سيسيون` | `swerex.runtime.remote.RemoteRuntime.create_session` | دالة |
| `سويريكس_رونتيم_ريموت_ريموت_رونتيم_اقرأ_ملف` | `swerex.runtime.remote.RemoteRuntime.read_file` | دالة |
| `سويريكس_رونتيم_ريموت_ريموت_رونتيم_اكتب_ملف` | `swerex.runtime.remote.RemoteRuntime.write_file` | دالة |
| `سويريكس_رونتيم_ريموت_ريموت_رونتيم_انتظار_ونتيل_اليف` | `swerex.runtime.remote.RemoteRuntime.wait_until_alive` | دالة |
| `سويريكس_رونتيم_ريموت_ريموت_رونتيم_شغّل_ين_سيسيون` | `swerex.runtime.remote.RemoteRuntime.run_in_session` | دالة |
| `سويريكس_رونتيم_ريموت_ريموت_رونتيم_فروم_إعداد` | `swerex.runtime.remote.RemoteRuntime.from_config` | دالة |
| `سويريكس_رونتيم_ريموت_ريموت_رونتيم_هل_اليف` | `swerex.runtime.remote.RemoteRuntime.is_alive` | دالة |
| `سويريكس_رونتيم_ريموت_ريموت_رونتيم_وبلود` | `swerex.runtime.remote.RemoteRuntime.upload` | دالة |
| `سويريكس_رونتيم_ريموت_ريموت_رونتيم_يكسيكوت` | `swerex.runtime.remote.RemoteRuntime.execute` | دالة |
| `سويريكس_رونتيم_لوكال_باش_سيسيون` | `swerex.runtime.local.BashSession` | دالة |
| `سويريكس_رونتيم_لوكال_باش_سيسيون_أغلق` | `swerex.runtime.local.BashSession.close` | دالة |
| `سويريكس_رونتيم_لوكال_باش_سيسيون_بدء` | `swerex.runtime.local.BashSession.start` | دالة |
| `سويريكس_رونتيم_لوكال_باش_سيسيون_شغّل` | `swerex.runtime.local.BashSession.run` | دالة |
| `سويريكس_رونتيم_لوكال_باش_سيسيون_ينتيراكت` | `swerex.runtime.local.BashSession.interact` | دالة |
| `سويريكس_رونتيم_لوكال_باش_سيسيون_ينتيروبت` | `swerex.runtime.local.BashSession.interrupt` | دالة |
| `سويريكس_رونتيم_لوكال_سيسيون` | `swerex.runtime.local.Session` | دالة |
| `سويريكس_رونتيم_لوكال_سيسيون_أغلق` | `swerex.runtime.local.Session.close` | دالة |
| `سويريكس_رونتيم_لوكال_سيسيون_بدء` | `swerex.runtime.local.Session.start` | دالة |
| `سويريكس_رونتيم_لوكال_سيسيون_شغّل` | `swerex.runtime.local.Session.run` | دالة |
| `سويريكس_رونتيم_لوكال_لوكال_رونتيم` | `swerex.runtime.local.LocalRuntime` | دالة |
| `سويريكس_رونتيم_لوكال_لوكال_رونتيم_أغلق` | `swerex.runtime.local.LocalRuntime.close` | دالة |
| `سويريكس_رونتيم_لوكال_لوكال_رونتيم_أغلق_سيسيون` | `swerex.runtime.local.LocalRuntime.close_session` | دالة |
| `سويريكس_رونتيم_لوكال_لوكال_رونتيم_إنشاء_سيسيون` | `swerex.runtime.local.LocalRuntime.create_session` | دالة |
| `سويريكس_رونتيم_لوكال_لوكال_رونتيم_اقرأ_ملف` | `swerex.runtime.local.LocalRuntime.read_file` | دالة |
| `سويريكس_رونتيم_لوكال_لوكال_رونتيم_اكتب_ملف` | `swerex.runtime.local.LocalRuntime.write_file` | دالة |
| `سويريكس_رونتيم_لوكال_لوكال_رونتيم_شغّل_ين_سيسيون` | `swerex.runtime.local.LocalRuntime.run_in_session` | دالة |
| `سويريكس_رونتيم_لوكال_لوكال_رونتيم_فروم_إعداد` | `swerex.runtime.local.LocalRuntime.from_config` | دالة |
| `سويريكس_رونتيم_لوكال_لوكال_رونتيم_هل_اليف` | `swerex.runtime.local.LocalRuntime.is_alive` | دالة |
| `سويريكس_رونتيم_لوكال_لوكال_رونتيم_وبلود` | `swerex.runtime.local.LocalRuntime.upload` | دالة |
| `سويريكس_رونتيم_لوكال_لوكال_رونتيم_يكسيكوت` | `swerex.runtime.local.LocalRuntime.execute` | دالة |
| `سويريكس_رونتيم_مجرد_أغلق_باش_سيسيون_ريسبونس` | `swerex.runtime.abstract.CloseBashSessionResponse` | دالة |
| `سويريكس_رونتيم_مجرد_أغلق_باش_سيسيون_ريكويست` | `swerex.runtime.abstract.CloseBashSessionRequest` | دالة |
| `سويريكس_رونتيم_مجرد_أغلق_ريسبونس` | `swerex.runtime.abstract.CloseResponse` | دالة |
| `سويريكس_رونتيم_مجرد_إنشاء_باش_سيسيون_ريسبونس` | `swerex.runtime.abstract.CreateBashSessionResponse` | دالة |
| `سويريكس_رونتيم_مجرد_إنشاء_باش_سيسيون_ريكويست` | `swerex.runtime.abstract.CreateBashSessionRequest` | دالة |
| `سويريكس_رونتيم_مجرد_اقرأ_ملف_ريسبونس` | `swerex.runtime.abstract.ReadFileResponse` | دالة |
| `سويريكس_رونتيم_مجرد_اقرأ_ملف_ريكويست` | `swerex.runtime.abstract.ReadFileRequest` | دالة |
| `سويريكس_رونتيم_مجرد_اكتب_ملف_ريسبونس` | `swerex.runtime.abstract.WriteFileResponse` | دالة |
| `سويريكس_رونتيم_مجرد_اكتب_ملف_ريكويست` | `swerex.runtime.abstract.WriteFileRequest` | دالة |
| `سويريكس_رونتيم_مجرد_باش_اكتيون` | `swerex.runtime.abstract.BashAction` | دالة |
| `سويريكس_رونتيم_مجرد_باش_وبسيرفاتيون` | `swerex.runtime.abstract.BashObservation` | دالة |
| `سويريكس_رونتيم_مجرد_باش_ينتيروبت_اكتيون` | `swerex.runtime.abstract.BashInterruptAction` | دالة |
| `سويريكس_رونتيم_مجرد_كوماند` | `swerex.runtime.abstract.Command` | دالة |
| `سويريكس_رونتيم_مجرد_كوماند_ريسبونس` | `swerex.runtime.abstract.CommandResponse` | دالة |
| `سويريكس_رونتيم_مجرد_مجرد_رونتيم` | `swerex.runtime.abstract.AbstractRuntime` | دالة |
| `سويريكس_رونتيم_مجرد_مجرد_رونتيم_أغلق` | `swerex.runtime.abstract.AbstractRuntime.close` | دالة |
| `سويريكس_رونتيم_مجرد_مجرد_رونتيم_أغلق_سيسيون` | `swerex.runtime.abstract.AbstractRuntime.close_session` | دالة |
| `سويريكس_رونتيم_مجرد_مجرد_رونتيم_إنشاء_سيسيون` | `swerex.runtime.abstract.AbstractRuntime.create_session` | دالة |
| `سويريكس_رونتيم_مجرد_مجرد_رونتيم_اقرأ_ملف` | `swerex.runtime.abstract.AbstractRuntime.read_file` | دالة |
| `سويريكس_رونتيم_مجرد_مجرد_رونتيم_اكتب_ملف` | `swerex.runtime.abstract.AbstractRuntime.write_file` | دالة |
| `سويريكس_رونتيم_مجرد_مجرد_رونتيم_شغّل_ين_سيسيون` | `swerex.runtime.abstract.AbstractRuntime.run_in_session` | دالة |
| `سويريكس_رونتيم_مجرد_مجرد_رونتيم_هل_اليف` | `swerex.runtime.abstract.AbstractRuntime.is_alive` | دالة |
| `سويريكس_رونتيم_مجرد_مجرد_رونتيم_وبلود` | `swerex.runtime.abstract.AbstractRuntime.upload` | دالة |
| `سويريكس_رونتيم_مجرد_مجرد_رونتيم_يكسيكوت` | `swerex.runtime.abstract.AbstractRuntime.execute` | دالة |
| `سويريكس_رونتيم_مجرد_هل_اليف_ريسبونس` | `swerex.runtime.abstract.IsAliveResponse` | دالة |
| `سويريكس_رونتيم_مجرد_وبلود_ريسبونس` | `swerex.runtime.abstract.UploadResponse` | دالة |
| `سويريكس_رونتيم_مجرد_وبلود_ريكويست` | `swerex.runtime.abstract.UploadRequest` | دالة |
| `سويريكس_سيرفير_أغلق` | `swerex.server.close` | دالة |
| `سويريكس_سيرفير_أغلق_سيسيون` | `swerex.server.close_session` | دالة |
| `سويريكس_سيرفير_إنشاء_سيسيون` | `swerex.server.create_session` | دالة |
| `سويريكس_سيرفير_استثناء_هاندلير` | `swerex.server.exception_handler` | دالة |
| `سويريكس_سيرفير_اقرأ_ملف` | `swerex.server.read_file` | دالة |
| `سويريكس_سيرفير_اكتب_ملف` | `swerex.server.write_file` | دالة |
| `سويريكس_سيرفير_اوثينتيكات` | `swerex.server.authenticate` | دالة |
| `سويريكس_سيرفير_روت` | `swerex.server.root` | دالة |
| `سويريكس_سيرفير_ريسبونس_ماناجير` | `swerex.server.ResponseManager` | دالة |
| `سويريكس_سيرفير_ريسبونس_ماناجير_جلب_ريسبونس` | `swerex.server.ResponseManager.get_response` | دالة |
| `سويريكس_سيرفير_ريسبونس_ماناجير_ضبط_ريسبونس` | `swerex.server.ResponseManager.set_response` | دالة |
| `سويريكس_سيرفير_سيرياليز_موديل` | `swerex.server.serialize_model` | دالة |
| `سويريكس_سيرفير_شغّل` | `swerex.server.run` | دالة |
| `سويريكس_سيرفير_مين` | `swerex.server.main` | دالة |
| `سويريكس_سيرفير_هاندل_ريكويست_يد` | `swerex.server.handle_request_id` | دالة |
| `سويريكس_سيرفير_هل_اليف` | `swerex.server.is_alive` | دالة |
| `سويريكس_سيرفير_وبلود` | `swerex.server.upload` | دالة |
| `سويريكس_سيرفير_يكسيكوت` | `swerex.server.execute` | دالة |
| `سويريكس_وتيلس_اوس_تيردون_احذف_تاسك_ديفينيتيونس` | `swerex.utils.aws_teardown.delete_task_definitions` | دالة |
| `سويريكس_وتيلس_اوس_تيردون_احذف_سيكوريتي_جراوبس` | `swerex.utils.aws_teardown.delete_security_groups` | دالة |
| `سويريكس_وتيلس_اوس_تيردون_احذف_يام_روليس` | `swerex.utils.aws_teardown.delete_iam_roles` | دالة |
| `سويريكس_وتيلس_اوس_تيردون_احذف_يكس_كلوستيرس` | `swerex.utils.aws_teardown.delete_ecs_clusters` | دالة |
| `سويريكس_وتيلس_اوس_تيردون_جلب_كونفيرماتيون` | `swerex.utils.aws_teardown.get_confirmation` | دالة |
| `سويريكس_وتيلس_اوس_تيردون_مين` | `swerex.utils.aws_teardown.main` | دالة |
| `سويريكس_وتيلس_اوس_تيردون_يملك_تارجيت_تاج` | `swerex.utils.aws_teardown.has_target_tag` | دالة |
| `سويريكس_وتيلس_اوس_جلب_اسم_هاش` | `swerex.utils.aws.get_name_hash` | دالة |
| `سويريكس_وتيلس_اوس_جلب_افتراضي_فبك_اند_سوبنيت` | `swerex.utils.aws.get_default_vpc_and_subnet` | دالة |
| `سويريكس_وتيلس_اوس_جلب_بوبليك_يب` | `swerex.utils.aws.get_public_ip` | دالة |
| `سويريكس_وتيلس_اوس_جلب_تاسك_ديفينيتيون` | `swerex.utils.aws.get_task_definition` | دالة |
| `سويريكس_وتيلس_اوس_جلب_سيكوريتي_جمّع` | `swerex.utils.aws.get_security_group` | دالة |
| `سويريكس_وتيلس_اوس_جلب_كلاودواتش_سجل_ورل` | `swerex.utils.aws.get_cloudwatch_log_url` | دالة |
| `سويريكس_وتيلس_اوس_جلب_كلوستير_ارن` | `swerex.utils.aws.get_cluster_arn` | دالة |
| `سويريكس_وتيلس_اوس_جلب_كونتينير_اسم` | `swerex.utils.aws.get_container_name` | دالة |
| `سويريكس_وتيلس_اوس_جلب_يكسيكوتيون_رول_ارن` | `swerex.utils.aws.get_execution_role_arn` | دالة |
| `سويريكس_وتيلس_اوس_شغّل_فارجات_تاسك` | `swerex.utils.aws.run_fargate_task` | دالة |
| `سويريكس_وتيلس_سجل_جلب_لوجير` | `swerex.utils.log.get_logger` | دالة |
| `سويريكس_وتيلس_سجل_ريجيستير_ثريد_اسم` | `swerex.utils.log.register_thread_name` | دالة |
| `سويريكس_وتيلس_فري_بورت_جد_فري_بورت` | `swerex.utils.free_port.find_free_port` | دالة |
| `سويريكس_يكسيبتيونس_باش_ينكوريكت_سينتاكس_خطأ` | `swerex.exceptions.BashIncorrectSyntaxError` | دالة |
| `سويريكس_يكسيبتيونس_دوكير_بول_خطأ` | `swerex.exceptions.DockerPullError` | دالة |
| `سويريكس_يكسيبتيونس_دومي_اوتبوتس_يكسهاوستيد_خطأ` | `swerex.exceptions.DummyOutputsExhaustedError` | دالة |
| `سويريكس_يكسيبتيونس_ديبلويمينت_ستارتوب_خطأ` | `swerex.exceptions.DeploymentStartupError` | دالة |
| `سويريكس_يكسيبتيونس_ديبلويمينت_نوت_ستارتيد_خطأ` | `swerex.exceptions.DeploymentNotStartedError` | دالة |
| `سويريكس_يكسيبتيونس_سويريكس_استثناء` | `swerex.exceptions.SwerexException` | دالة |
| `سويريكس_يكسيبتيونس_سيسيون_دويس_نوت_يكسيست_خطأ` | `swerex.exceptions.SessionDoesNotExistError` | دالة |
| `سويريكس_يكسيبتيونس_سيسيون_نوت_ينيتياليزيد_خطأ` | `swerex.exceptions.SessionNotInitializedError` | دالة |
| `سويريكس_يكسيبتيونس_سيسيون_يكسيستس_خطأ` | `swerex.exceptions.SessionExistsError` | دالة |
| `سويريكس_يكسيبتيونس_كوماند_مهلة_خطأ` | `swerex.exceptions.CommandTimeoutError` | دالة |
| `سويريكس_يكسيبتيونس_نو_يكسيت_كود_خطأ` | `swerex.exceptions.NoExitCodeError` | دالة |
| `سويريكس_يكسيبتيونس_نون_زيرو_يكسيت_كود_خطأ` | `swerex.exceptions.NonZeroExitCodeError` | دالة |
| `سويريكس_باكاج_NAME` | `swerex.PACKAGE_NAME` | ثابت |
| `سويريكس_ديبلويمينت_دوكير_باكاج_NAME` | `swerex.deployment.docker.PACKAGE_NAME` | ثابت |
| `سويريكس_ديبلويمينت_دوكير_ريموت_يكسيكوتابل_NAME` | `swerex.deployment.docker.REMOTE_EXECUTABLE_NAME` | ثابت |
| `سويريكس_ديبلويمينت_فارجات_باكاج_NAME` | `swerex.deployment.fargate.PACKAGE_NAME` | ثابت |
| `سويريكس_ديبلويمينت_فارجات_ريموت_يكسيكوتابل_NAME` | `swerex.deployment.fargate.REMOTE_EXECUTABLE_NAME` | ثابت |
| `سويريكس_ديبلويمينت_مودال_باكاج_NAME` | `swerex.deployment.modal.PACKAGE_NAME` | ثابت |
| `سويريكس_ديبلويمينت_مودال_ريموت_يكسيكوتابل_NAME` | `swerex.deployment.modal.REMOTE_EXECUTABLE_NAME` | ثابت |
| `سويريكس_ريموت_يكسيكوتابل_NAME` | `swerex.REMOTE_EXECUTABLE_NAME` | ثابت |
| `سويريكس_سيرفير_AUTH_TOKEN` | `swerex.server.AUTH_TOKEN` | ثابت |
