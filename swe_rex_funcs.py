"""مولّد تلقائياً — مكتبة swe_rex لـ APL.

مكتبة swerex للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية swerex، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SWE_REX_FUNCS = {
    "سويريكس_ديبلويمينت_إعداد_جلب_ديبلويمينت": "swerex.deployment.config.get_deployment",
    "سويريكس_ديبلويمينت_إعداد_دوكير_ديبلويمينت_إعداد": "swerex.deployment.config.DockerDeploymentConfig",
    "سويريكس_ديبلويمينت_إعداد_دوكير_ديبلويمينت_إعداد_جلب_ديبلويمينت": "swerex.deployment.config.DockerDeploymentConfig.get_deployment",
    "سويريكس_ديبلويمينت_إعداد_دوكير_ديبلويمينت_إعداد_فاليدات_بلاتفورم_ارجس": "swerex.deployment.config.DockerDeploymentConfig.validate_platform_args",
    "سويريكس_ديبلويمينت_إعداد_دومي_ديبلويمينت_إعداد": "swerex.deployment.config.DummyDeploymentConfig",
    "سويريكس_ديبلويمينت_إعداد_دومي_ديبلويمينت_إعداد_جلب_ديبلويمينت": "swerex.deployment.config.DummyDeploymentConfig.get_deployment",
    "سويريكس_ديبلويمينت_إعداد_ديتونا_ديبلويمينت_إعداد": "swerex.deployment.config.DaytonaDeploymentConfig",
    "سويريكس_ديبلويمينت_إعداد_ديتونا_ديبلويمينت_إعداد_جلب_ديبلويمينت": "swerex.deployment.config.DaytonaDeploymentConfig.get_deployment",
    "سويريكس_ديبلويمينت_إعداد_ريموت_ديبلويمينت_إعداد": "swerex.deployment.config.RemoteDeploymentConfig",
    "سويريكس_ديبلويمينت_إعداد_ريموت_ديبلويمينت_إعداد_جلب_ديبلويمينت": "swerex.deployment.config.RemoteDeploymentConfig.get_deployment",
    "سويريكس_ديبلويمينت_إعداد_فارجات_ديبلويمينت_إعداد": "swerex.deployment.config.FargateDeploymentConfig",
    "سويريكس_ديبلويمينت_إعداد_فارجات_ديبلويمينت_إعداد_جلب_ديبلويمينت": "swerex.deployment.config.FargateDeploymentConfig.get_deployment",
    "سويريكس_ديبلويمينت_إعداد_لوكال_ديبلويمينت_إعداد": "swerex.deployment.config.LocalDeploymentConfig",
    "سويريكس_ديبلويمينت_إعداد_لوكال_ديبلويمينت_إعداد_جلب_ديبلويمينت": "swerex.deployment.config.LocalDeploymentConfig.get_deployment",
    "سويريكس_ديبلويمينت_إعداد_مودال_ديبلويمينت_إعداد": "swerex.deployment.config.ModalDeploymentConfig",
    "سويريكس_ديبلويمينت_إعداد_مودال_ديبلويمينت_إعداد_جلب_ديبلويمينت": "swerex.deployment.config.ModalDeploymentConfig.get_deployment",
    "سويريكس_ديبلويمينت_دوكير_دوكير_ديبلويمينت": "swerex.deployment.docker.DockerDeployment",
    "سويريكس_ديبلويمينت_دوكير_دوكير_ديبلويمينت_أضف_هوك": "swerex.deployment.docker.DockerDeployment.add_hook",
    "سويريكس_ديبلويمينت_دوكير_دوكير_ديبلويمينت_إيقاف": "swerex.deployment.docker.DockerDeployment.stop",
    "سويريكس_ديبلويمينت_دوكير_دوكير_ديبلويمينت_بدء": "swerex.deployment.docker.DockerDeployment.start",
    "سويريكس_ديبلويمينت_دوكير_دوكير_ديبلويمينت_فروم_إعداد": "swerex.deployment.docker.DockerDeployment.from_config",
    "سويريكس_ديبلويمينت_دوكير_دوكير_ديبلويمينت_هل_اليف": "swerex.deployment.docker.DockerDeployment.is_alive",
    "سويريكس_ديبلويمينت_دومي_دومي_ديبلويمينت": "swerex.deployment.dummy.DummyDeployment",
    "سويريكس_ديبلويمينت_دومي_دومي_ديبلويمينت_أضف_هوك": "swerex.deployment.dummy.DummyDeployment.add_hook",
    "سويريكس_ديبلويمينت_دومي_دومي_ديبلويمينت_إيقاف": "swerex.deployment.dummy.DummyDeployment.stop",
    "سويريكس_ديبلويمينت_دومي_دومي_ديبلويمينت_بدء": "swerex.deployment.dummy.DummyDeployment.start",
    "سويريكس_ديبلويمينت_دومي_دومي_ديبلويمينت_فروم_إعداد": "swerex.deployment.dummy.DummyDeployment.from_config",
    "سويريكس_ديبلويمينت_دومي_دومي_ديبلويمينت_هل_اليف": "swerex.deployment.dummy.DummyDeployment.is_alive",
    "سويريكس_ديبلويمينت_ريموت_ريموت_ديبلويمينت": "swerex.deployment.remote.RemoteDeployment",
    "سويريكس_ديبلويمينت_ريموت_ريموت_ديبلويمينت_أضف_هوك": "swerex.deployment.remote.RemoteDeployment.add_hook",
    "سويريكس_ديبلويمينت_ريموت_ريموت_ديبلويمينت_إيقاف": "swerex.deployment.remote.RemoteDeployment.stop",
    "سويريكس_ديبلويمينت_ريموت_ريموت_ديبلويمينت_بدء": "swerex.deployment.remote.RemoteDeployment.start",
    "سويريكس_ديبلويمينت_ريموت_ريموت_ديبلويمينت_فروم_إعداد": "swerex.deployment.remote.RemoteDeployment.from_config",
    "سويريكس_ديبلويمينت_ريموت_ريموت_ديبلويمينت_هل_اليف": "swerex.deployment.remote.RemoteDeployment.is_alive",
    "سويريكس_ديبلويمينت_فارجات_فارجات_ديبلويمينت": "swerex.deployment.fargate.FargateDeployment",
    "سويريكس_ديبلويمينت_فارجات_فارجات_ديبلويمينت_أضف_هوك": "swerex.deployment.fargate.FargateDeployment.add_hook",
    "سويريكس_ديبلويمينت_فارجات_فارجات_ديبلويمينت_إيقاف": "swerex.deployment.fargate.FargateDeployment.stop",
    "سويريكس_ديبلويمينت_فارجات_فارجات_ديبلويمينت_بدء": "swerex.deployment.fargate.FargateDeployment.start",
    "سويريكس_ديبلويمينت_فارجات_فارجات_ديبلويمينت_فروم_إعداد": "swerex.deployment.fargate.FargateDeployment.from_config",
    "سويريكس_ديبلويمينت_فارجات_فارجات_ديبلويمينت_هل_اليف": "swerex.deployment.fargate.FargateDeployment.is_alive",
    "سويريكس_ديبلويمينت_لوكال_لوكال_ديبلويمينت": "swerex.deployment.local.LocalDeployment",
    "سويريكس_ديبلويمينت_لوكال_لوكال_ديبلويمينت_أضف_هوك": "swerex.deployment.local.LocalDeployment.add_hook",
    "سويريكس_ديبلويمينت_لوكال_لوكال_ديبلويمينت_إيقاف": "swerex.deployment.local.LocalDeployment.stop",
    "سويريكس_ديبلويمينت_لوكال_لوكال_ديبلويمينت_بدء": "swerex.deployment.local.LocalDeployment.start",
    "سويريكس_ديبلويمينت_لوكال_لوكال_ديبلويمينت_فروم_إعداد": "swerex.deployment.local.LocalDeployment.from_config",
    "سويريكس_ديبلويمينت_لوكال_لوكال_ديبلويمينت_هل_اليف": "swerex.deployment.local.LocalDeployment.is_alive",
    "سويريكس_ديبلويمينت_مجرد_مجرد_ديبلويمينت": "swerex.deployment.abstract.AbstractDeployment",
    "سويريكس_ديبلويمينت_مجرد_مجرد_ديبلويمينت_أضف_هوك": "swerex.deployment.abstract.AbstractDeployment.add_hook",
    "سويريكس_ديبلويمينت_مجرد_مجرد_ديبلويمينت_إيقاف": "swerex.deployment.abstract.AbstractDeployment.stop",
    "سويريكس_ديبلويمينت_مجرد_مجرد_ديبلويمينت_بدء": "swerex.deployment.abstract.AbstractDeployment.start",
    "سويريكس_ديبلويمينت_مجرد_مجرد_ديبلويمينت_هل_اليف": "swerex.deployment.abstract.AbstractDeployment.is_alive",
    "سويريكس_ديبلويمينت_مودال_مودال_ديبلويمينت": "swerex.deployment.modal.ModalDeployment",
    "سويريكس_ديبلويمينت_مودال_مودال_ديبلويمينت_أضف_هوك": "swerex.deployment.modal.ModalDeployment.add_hook",
    "سويريكس_ديبلويمينت_مودال_مودال_ديبلويمينت_إيقاف": "swerex.deployment.modal.ModalDeployment.stop",
    "سويريكس_ديبلويمينت_مودال_مودال_ديبلويمينت_بدء": "swerex.deployment.modal.ModalDeployment.start",
    "سويريكس_ديبلويمينت_مودال_مودال_ديبلويمينت_جلب_مودال_سجل_ورل": "swerex.deployment.modal.ModalDeployment.get_modal_log_url",
    "سويريكس_ديبلويمينت_مودال_مودال_ديبلويمينت_فروم_إعداد": "swerex.deployment.modal.ModalDeployment.from_config",
    "سويريكس_ديبلويمينت_مودال_مودال_ديبلويمينت_هل_اليف": "swerex.deployment.modal.ModalDeployment.is_alive",
    "سويريكس_ديبلويمينت_هوكس_ستاتوس_ضبط_ستاتوس_ديبلويمينت_هوك": "swerex.deployment.hooks.status.SetStatusDeploymentHook",
    "سويريكس_ديبلويمينت_هوكس_ستاتوس_ضبط_ستاتوس_ديبلويمينت_هوك_عند_كوستوم_ستيب": "swerex.deployment.hooks.status.SetStatusDeploymentHook.on_custom_step",
    "سويريكس_ديبلويمينت_هوكس_مجرد_ديبلويمينت_هوك": "swerex.deployment.hooks.abstract.DeploymentHook",
    "سويريكس_ديبلويمينت_هوكس_مجرد_ديبلويمينت_هوك_عند_كوستوم_ستيب": "swerex.deployment.hooks.abstract.DeploymentHook.on_custom_step",
    "سويريكس_ديبلويمينت_هوكس_مجرد_كومبينيد_ديبلويمينت_هوك": "swerex.deployment.hooks.abstract.CombinedDeploymentHook",
    "سويريكس_ديبلويمينت_هوكس_مجرد_كومبينيد_ديبلويمينت_هوك_أضف_هوك": "swerex.deployment.hooks.abstract.CombinedDeploymentHook.add_hook",
    "سويريكس_ديبلويمينت_هوكس_مجرد_كومبينيد_ديبلويمينت_هوك_عند_كوستوم_ستيب": "swerex.deployment.hooks.abstract.CombinedDeploymentHook.on_custom_step",
    "سويريكس_رونتيم_إعداد_جلب_رونتيم": "swerex.runtime.config.get_runtime",
    "سويريكس_رونتيم_إعداد_دومي_رونتيم_إعداد": "swerex.runtime.config.DummyRuntimeConfig",
    "سويريكس_رونتيم_إعداد_دومي_رونتيم_إعداد_جلب_رونتيم": "swerex.runtime.config.DummyRuntimeConfig.get_runtime",
    "سويريكس_رونتيم_إعداد_ريموت_رونتيم_إعداد": "swerex.runtime.config.RemoteRuntimeConfig",
    "سويريكس_رونتيم_إعداد_ريموت_رونتيم_إعداد_جلب_رونتيم": "swerex.runtime.config.RemoteRuntimeConfig.get_runtime",
    "سويريكس_رونتيم_إعداد_لوكال_رونتيم_إعداد": "swerex.runtime.config.LocalRuntimeConfig",
    "سويريكس_رونتيم_إعداد_لوكال_رونتيم_إعداد_جلب_رونتيم": "swerex.runtime.config.LocalRuntimeConfig.get_runtime",
    "سويريكس_رونتيم_دومي_دومي_رونتيم": "swerex.runtime.dummy.DummyRuntime",
    "سويريكس_رونتيم_دومي_دومي_رونتيم_أغلق": "swerex.runtime.dummy.DummyRuntime.close",
    "سويريكس_رونتيم_دومي_دومي_رونتيم_أغلق_سيسيون": "swerex.runtime.dummy.DummyRuntime.close_session",
    "سويريكس_رونتيم_دومي_دومي_رونتيم_إنشاء_سيسيون": "swerex.runtime.dummy.DummyRuntime.create_session",
    "سويريكس_رونتيم_دومي_دومي_رونتيم_اقرأ_ملف": "swerex.runtime.dummy.DummyRuntime.read_file",
    "سويريكس_رونتيم_دومي_دومي_رونتيم_اكتب_ملف": "swerex.runtime.dummy.DummyRuntime.write_file",
    "سويريكس_رونتيم_دومي_دومي_رونتيم_شغّل_ين_سيسيون": "swerex.runtime.dummy.DummyRuntime.run_in_session",
    "سويريكس_رونتيم_دومي_دومي_رونتيم_فروم_إعداد": "swerex.runtime.dummy.DummyRuntime.from_config",
    "سويريكس_رونتيم_دومي_دومي_رونتيم_هل_اليف": "swerex.runtime.dummy.DummyRuntime.is_alive",
    "سويريكس_رونتيم_دومي_دومي_رونتيم_وبلود": "swerex.runtime.dummy.DummyRuntime.upload",
    "سويريكس_رونتيم_دومي_دومي_رونتيم_يكسيكوت": "swerex.runtime.dummy.DummyRuntime.execute",
    "سويريكس_رونتيم_ريموت_ريموت_رونتيم": "swerex.runtime.remote.RemoteRuntime",
    "سويريكس_رونتيم_ريموت_ريموت_رونتيم_أغلق": "swerex.runtime.remote.RemoteRuntime.close",
    "سويريكس_رونتيم_ريموت_ريموت_رونتيم_أغلق_سيسيون": "swerex.runtime.remote.RemoteRuntime.close_session",
    "سويريكس_رونتيم_ريموت_ريموت_رونتيم_إنشاء_سيسيون": "swerex.runtime.remote.RemoteRuntime.create_session",
    "سويريكس_رونتيم_ريموت_ريموت_رونتيم_اقرأ_ملف": "swerex.runtime.remote.RemoteRuntime.read_file",
    "سويريكس_رونتيم_ريموت_ريموت_رونتيم_اكتب_ملف": "swerex.runtime.remote.RemoteRuntime.write_file",
    "سويريكس_رونتيم_ريموت_ريموت_رونتيم_انتظار_ونتيل_اليف": "swerex.runtime.remote.RemoteRuntime.wait_until_alive",
    "سويريكس_رونتيم_ريموت_ريموت_رونتيم_شغّل_ين_سيسيون": "swerex.runtime.remote.RemoteRuntime.run_in_session",
    "سويريكس_رونتيم_ريموت_ريموت_رونتيم_فروم_إعداد": "swerex.runtime.remote.RemoteRuntime.from_config",
    "سويريكس_رونتيم_ريموت_ريموت_رونتيم_هل_اليف": "swerex.runtime.remote.RemoteRuntime.is_alive",
    "سويريكس_رونتيم_ريموت_ريموت_رونتيم_وبلود": "swerex.runtime.remote.RemoteRuntime.upload",
    "سويريكس_رونتيم_ريموت_ريموت_رونتيم_يكسيكوت": "swerex.runtime.remote.RemoteRuntime.execute",
    "سويريكس_رونتيم_لوكال_باش_سيسيون": "swerex.runtime.local.BashSession",
    "سويريكس_رونتيم_لوكال_باش_سيسيون_أغلق": "swerex.runtime.local.BashSession.close",
    "سويريكس_رونتيم_لوكال_باش_سيسيون_بدء": "swerex.runtime.local.BashSession.start",
    "سويريكس_رونتيم_لوكال_باش_سيسيون_شغّل": "swerex.runtime.local.BashSession.run",
    "سويريكس_رونتيم_لوكال_باش_سيسيون_ينتيراكت": "swerex.runtime.local.BashSession.interact",
    "سويريكس_رونتيم_لوكال_باش_سيسيون_ينتيروبت": "swerex.runtime.local.BashSession.interrupt",
    "سويريكس_رونتيم_لوكال_سيسيون": "swerex.runtime.local.Session",
    "سويريكس_رونتيم_لوكال_سيسيون_أغلق": "swerex.runtime.local.Session.close",
    "سويريكس_رونتيم_لوكال_سيسيون_بدء": "swerex.runtime.local.Session.start",
    "سويريكس_رونتيم_لوكال_سيسيون_شغّل": "swerex.runtime.local.Session.run",
    "سويريكس_رونتيم_لوكال_لوكال_رونتيم": "swerex.runtime.local.LocalRuntime",
    "سويريكس_رونتيم_لوكال_لوكال_رونتيم_أغلق": "swerex.runtime.local.LocalRuntime.close",
    "سويريكس_رونتيم_لوكال_لوكال_رونتيم_أغلق_سيسيون": "swerex.runtime.local.LocalRuntime.close_session",
    "سويريكس_رونتيم_لوكال_لوكال_رونتيم_إنشاء_سيسيون": "swerex.runtime.local.LocalRuntime.create_session",
    "سويريكس_رونتيم_لوكال_لوكال_رونتيم_اقرأ_ملف": "swerex.runtime.local.LocalRuntime.read_file",
    "سويريكس_رونتيم_لوكال_لوكال_رونتيم_اكتب_ملف": "swerex.runtime.local.LocalRuntime.write_file",
    "سويريكس_رونتيم_لوكال_لوكال_رونتيم_شغّل_ين_سيسيون": "swerex.runtime.local.LocalRuntime.run_in_session",
    "سويريكس_رونتيم_لوكال_لوكال_رونتيم_فروم_إعداد": "swerex.runtime.local.LocalRuntime.from_config",
    "سويريكس_رونتيم_لوكال_لوكال_رونتيم_هل_اليف": "swerex.runtime.local.LocalRuntime.is_alive",
    "سويريكس_رونتيم_لوكال_لوكال_رونتيم_وبلود": "swerex.runtime.local.LocalRuntime.upload",
    "سويريكس_رونتيم_لوكال_لوكال_رونتيم_يكسيكوت": "swerex.runtime.local.LocalRuntime.execute",
    "سويريكس_رونتيم_مجرد_أغلق_باش_سيسيون_ريسبونس": "swerex.runtime.abstract.CloseBashSessionResponse",
    "سويريكس_رونتيم_مجرد_أغلق_باش_سيسيون_ريكويست": "swerex.runtime.abstract.CloseBashSessionRequest",
    "سويريكس_رونتيم_مجرد_أغلق_ريسبونس": "swerex.runtime.abstract.CloseResponse",
    "سويريكس_رونتيم_مجرد_إنشاء_باش_سيسيون_ريسبونس": "swerex.runtime.abstract.CreateBashSessionResponse",
    "سويريكس_رونتيم_مجرد_إنشاء_باش_سيسيون_ريكويست": "swerex.runtime.abstract.CreateBashSessionRequest",
    "سويريكس_رونتيم_مجرد_اقرأ_ملف_ريسبونس": "swerex.runtime.abstract.ReadFileResponse",
    "سويريكس_رونتيم_مجرد_اقرأ_ملف_ريكويست": "swerex.runtime.abstract.ReadFileRequest",
    "سويريكس_رونتيم_مجرد_اكتب_ملف_ريسبونس": "swerex.runtime.abstract.WriteFileResponse",
    "سويريكس_رونتيم_مجرد_اكتب_ملف_ريكويست": "swerex.runtime.abstract.WriteFileRequest",
    "سويريكس_رونتيم_مجرد_باش_اكتيون": "swerex.runtime.abstract.BashAction",
    "سويريكس_رونتيم_مجرد_باش_وبسيرفاتيون": "swerex.runtime.abstract.BashObservation",
    "سويريكس_رونتيم_مجرد_باش_ينتيروبت_اكتيون": "swerex.runtime.abstract.BashInterruptAction",
    "سويريكس_رونتيم_مجرد_كوماند": "swerex.runtime.abstract.Command",
    "سويريكس_رونتيم_مجرد_كوماند_ريسبونس": "swerex.runtime.abstract.CommandResponse",
    "سويريكس_رونتيم_مجرد_مجرد_رونتيم": "swerex.runtime.abstract.AbstractRuntime",
    "سويريكس_رونتيم_مجرد_مجرد_رونتيم_أغلق": "swerex.runtime.abstract.AbstractRuntime.close",
    "سويريكس_رونتيم_مجرد_مجرد_رونتيم_أغلق_سيسيون": "swerex.runtime.abstract.AbstractRuntime.close_session",
    "سويريكس_رونتيم_مجرد_مجرد_رونتيم_إنشاء_سيسيون": "swerex.runtime.abstract.AbstractRuntime.create_session",
    "سويريكس_رونتيم_مجرد_مجرد_رونتيم_اقرأ_ملف": "swerex.runtime.abstract.AbstractRuntime.read_file",
    "سويريكس_رونتيم_مجرد_مجرد_رونتيم_اكتب_ملف": "swerex.runtime.abstract.AbstractRuntime.write_file",
    "سويريكس_رونتيم_مجرد_مجرد_رونتيم_شغّل_ين_سيسيون": "swerex.runtime.abstract.AbstractRuntime.run_in_session",
    "سويريكس_رونتيم_مجرد_مجرد_رونتيم_هل_اليف": "swerex.runtime.abstract.AbstractRuntime.is_alive",
    "سويريكس_رونتيم_مجرد_مجرد_رونتيم_وبلود": "swerex.runtime.abstract.AbstractRuntime.upload",
    "سويريكس_رونتيم_مجرد_مجرد_رونتيم_يكسيكوت": "swerex.runtime.abstract.AbstractRuntime.execute",
    "سويريكس_رونتيم_مجرد_هل_اليف_ريسبونس": "swerex.runtime.abstract.IsAliveResponse",
    "سويريكس_رونتيم_مجرد_وبلود_ريسبونس": "swerex.runtime.abstract.UploadResponse",
    "سويريكس_رونتيم_مجرد_وبلود_ريكويست": "swerex.runtime.abstract.UploadRequest",
    "سويريكس_سيرفير_أغلق": "swerex.server.close",
    "سويريكس_سيرفير_أغلق_سيسيون": "swerex.server.close_session",
    "سويريكس_سيرفير_إنشاء_سيسيون": "swerex.server.create_session",
    "سويريكس_سيرفير_استثناء_هاندلير": "swerex.server.exception_handler",
    "سويريكس_سيرفير_اقرأ_ملف": "swerex.server.read_file",
    "سويريكس_سيرفير_اكتب_ملف": "swerex.server.write_file",
    "سويريكس_سيرفير_اوثينتيكات": "swerex.server.authenticate",
    "سويريكس_سيرفير_روت": "swerex.server.root",
    "سويريكس_سيرفير_ريسبونس_ماناجير": "swerex.server.ResponseManager",
    "سويريكس_سيرفير_ريسبونس_ماناجير_جلب_ريسبونس": "swerex.server.ResponseManager.get_response",
    "سويريكس_سيرفير_ريسبونس_ماناجير_ضبط_ريسبونس": "swerex.server.ResponseManager.set_response",
    "سويريكس_سيرفير_سيرياليز_موديل": "swerex.server.serialize_model",
    "سويريكس_سيرفير_شغّل": "swerex.server.run",
    "سويريكس_سيرفير_مين": "swerex.server.main",
    "سويريكس_سيرفير_هاندل_ريكويست_يد": "swerex.server.handle_request_id",
    "سويريكس_سيرفير_هل_اليف": "swerex.server.is_alive",
    "سويريكس_سيرفير_وبلود": "swerex.server.upload",
    "سويريكس_سيرفير_يكسيكوت": "swerex.server.execute",
    "سويريكس_وتيلس_اوس_تيردون_احذف_تاسك_ديفينيتيونس": "swerex.utils.aws_teardown.delete_task_definitions",
    "سويريكس_وتيلس_اوس_تيردون_احذف_سيكوريتي_جراوبس": "swerex.utils.aws_teardown.delete_security_groups",
    "سويريكس_وتيلس_اوس_تيردون_احذف_يام_روليس": "swerex.utils.aws_teardown.delete_iam_roles",
    "سويريكس_وتيلس_اوس_تيردون_احذف_يكس_كلوستيرس": "swerex.utils.aws_teardown.delete_ecs_clusters",
    "سويريكس_وتيلس_اوس_تيردون_جلب_كونفيرماتيون": "swerex.utils.aws_teardown.get_confirmation",
    "سويريكس_وتيلس_اوس_تيردون_مين": "swerex.utils.aws_teardown.main",
    "سويريكس_وتيلس_اوس_تيردون_يملك_تارجيت_تاج": "swerex.utils.aws_teardown.has_target_tag",
    "سويريكس_وتيلس_اوس_جلب_اسم_هاش": "swerex.utils.aws.get_name_hash",
    "سويريكس_وتيلس_اوس_جلب_افتراضي_فبك_اند_سوبنيت": "swerex.utils.aws.get_default_vpc_and_subnet",
    "سويريكس_وتيلس_اوس_جلب_بوبليك_يب": "swerex.utils.aws.get_public_ip",
    "سويريكس_وتيلس_اوس_جلب_تاسك_ديفينيتيون": "swerex.utils.aws.get_task_definition",
    "سويريكس_وتيلس_اوس_جلب_سيكوريتي_جمّع": "swerex.utils.aws.get_security_group",
    "سويريكس_وتيلس_اوس_جلب_كلاودواتش_سجل_ورل": "swerex.utils.aws.get_cloudwatch_log_url",
    "سويريكس_وتيلس_اوس_جلب_كلوستير_ارن": "swerex.utils.aws.get_cluster_arn",
    "سويريكس_وتيلس_اوس_جلب_كونتينير_اسم": "swerex.utils.aws.get_container_name",
    "سويريكس_وتيلس_اوس_جلب_يكسيكوتيون_رول_ارن": "swerex.utils.aws.get_execution_role_arn",
    "سويريكس_وتيلس_اوس_شغّل_فارجات_تاسك": "swerex.utils.aws.run_fargate_task",
    "سويريكس_وتيلس_سجل_جلب_لوجير": "swerex.utils.log.get_logger",
    "سويريكس_وتيلس_سجل_ريجيستير_ثريد_اسم": "swerex.utils.log.register_thread_name",
    "سويريكس_وتيلس_فري_بورت_جد_فري_بورت": "swerex.utils.free_port.find_free_port",
    "سويريكس_يكسيبتيونس_باش_ينكوريكت_سينتاكس_خطأ": "swerex.exceptions.BashIncorrectSyntaxError",
    "سويريكس_يكسيبتيونس_دوكير_بول_خطأ": "swerex.exceptions.DockerPullError",
    "سويريكس_يكسيبتيونس_دومي_اوتبوتس_يكسهاوستيد_خطأ": "swerex.exceptions.DummyOutputsExhaustedError",
    "سويريكس_يكسيبتيونس_ديبلويمينت_ستارتوب_خطأ": "swerex.exceptions.DeploymentStartupError",
    "سويريكس_يكسيبتيونس_ديبلويمينت_نوت_ستارتيد_خطأ": "swerex.exceptions.DeploymentNotStartedError",
    "سويريكس_يكسيبتيونس_سويريكس_استثناء": "swerex.exceptions.SwerexException",
    "سويريكس_يكسيبتيونس_سيسيون_دويس_نوت_يكسيست_خطأ": "swerex.exceptions.SessionDoesNotExistError",
    "سويريكس_يكسيبتيونس_سيسيون_نوت_ينيتياليزيد_خطأ": "swerex.exceptions.SessionNotInitializedError",
    "سويريكس_يكسيبتيونس_سيسيون_يكسيستس_خطأ": "swerex.exceptions.SessionExistsError",
    "سويريكس_يكسيبتيونس_كوماند_مهلة_خطأ": "swerex.exceptions.CommandTimeoutError",
    "سويريكس_يكسيبتيونس_نو_يكسيت_كود_خطأ": "swerex.exceptions.NoExitCodeError",
    "سويريكس_يكسيبتيونس_نون_زيرو_يكسيت_كود_خطأ": "swerex.exceptions.NonZeroExitCodeError",
}

SWE_REX_CONSTS = {
    "سويريكس_باكاج_NAME": "swerex.PACKAGE_NAME",
    "سويريكس_ديبلويمينت_دوكير_باكاج_NAME": "swerex.deployment.docker.PACKAGE_NAME",
    "سويريكس_ديبلويمينت_دوكير_ريموت_يكسيكوتابل_NAME": "swerex.deployment.docker.REMOTE_EXECUTABLE_NAME",
    "سويريكس_ديبلويمينت_فارجات_باكاج_NAME": "swerex.deployment.fargate.PACKAGE_NAME",
    "سويريكس_ديبلويمينت_فارجات_ريموت_يكسيكوتابل_NAME": "swerex.deployment.fargate.REMOTE_EXECUTABLE_NAME",
    "سويريكس_ديبلويمينت_مودال_باكاج_NAME": "swerex.deployment.modal.PACKAGE_NAME",
    "سويريكس_ديبلويمينت_مودال_ريموت_يكسيكوتابل_NAME": "swerex.deployment.modal.REMOTE_EXECUTABLE_NAME",
    "سويريكس_ريموت_يكسيكوتابل_NAME": "swerex.REMOTE_EXECUTABLE_NAME",
    "سويريكس_سيرفير_AUTH_TOKEN": "swerex.server.AUTH_TOKEN",
}

IMPORT_MODULES = ['swerex', 'swerex.deployment.abstract', 'swerex.deployment.config', 'swerex.deployment.docker', 'swerex.deployment.dummy', 'swerex.deployment.fargate', 'swerex.deployment.hooks.abstract', 'swerex.deployment.hooks.status', 'swerex.deployment.local', 'swerex.deployment.modal', 'swerex.deployment.remote', 'swerex.exceptions', 'swerex.runtime.abstract', 'swerex.runtime.config', 'swerex.runtime.dummy', 'swerex.runtime.local', 'swerex.runtime.remote', 'swerex.server', 'swerex.utils.aws', 'swerex.utils.aws_teardown', 'swerex.utils.free_port', 'swerex.utils.log']
IMPORT_CHECK = r"(?<![\w.])(?:swerex)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SWE_REX_HELP = [
    "# swe_rex - مكتبة swerex للغة APL",
]

_SWE_REX_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _swe_rex_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SWE_REX_CONSTS:
        return SWE_REX_CONSTS[word]
    if word in SWE_REX_FUNCS:
        return SWE_REX_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SWE_REX_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SWE_REX_TOKEN.sub(_swe_rex_replace, text)
