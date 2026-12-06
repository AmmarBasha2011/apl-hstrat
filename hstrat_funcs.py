"""مولّد تلقائياً — مكتبة hstrat لـ APL.

مكتبة hstrat للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية hstrat، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

HSTRAT_FUNCS = {
    "هسترات_تيست_دريف_بيرفيكت_تراكينج_جارباج_كوليكتينج_فيلو_تراكير": "hstrat.test_drive.perfect_tracking.GarbageCollectingPhyloTracker",
    "هسترات_تيست_دريف_بيرفيكت_تراكينج_جارباج_كوليكتينج_فيلو_تراكير_ابلي_لوك_باستيوفيرس": "hstrat.test_drive.perfect_tracking.GarbageCollectingPhyloTracker.ApplyLocPasteovers",
    "هسترات_تيست_دريف_بيرفيكت_تراكينج_جارباج_كوليكتينج_فيلو_تراكير_ابلي_لوك_سوابس": "hstrat.test_drive.perfect_tracking.GarbageCollectingPhyloTracker.ApplyLocSwaps",
    "هسترات_تيست_دريف_بيرفيكت_تراكينج_جارباج_كوليكتينج_فيلو_تراكير_كومبيل_فيلوجيني": "hstrat.test_drive.perfect_tracking.GarbageCollectingPhyloTracker.CompilePhylogeny",
    "هسترات_تيست_دريف_بيرفيكت_تراكينج_جارباج_كوليكتينج_فيلو_تراكير_يلابس_جينيراتيون": "hstrat.test_drive.perfect_tracking.GarbageCollectingPhyloTracker.ElapseGeneration",
    "هسترات_تيست_دريف_ديسيند_تيمبلات_فيلوجيني_ديسيند_تيمبلات_فيلوجيني_اليفيستد": "hstrat.test_drive.descend_template_phylogeny_.descend_template_phylogeny_alifestd",
    "هسترات_جوكستابوسيتيون_جلب_الترتيب_كومون_رانك_بيتوين": "hstrat.juxtaposition.get_nth_common_rank_between",
    "هسترات_جوكستابوسيتيون_كالك_أدنى_يمبلاوسيبل_سبورياوس_كونسيكوتيف_ديفيرينتيا_كوليسيونس_بيتوين": "hstrat.juxtaposition.calc_min_implausible_spurious_consecutive_differentia_collisions_between",
    "هسترات_جوكستابوسيتيون_كالك_بروبابيليتي_ديفيرينتيا_كوليسيون_بيتوين": "hstrat.juxtaposition.calc_probability_differentia_collision_between",
    "هسترات_جوكستابوسيتيون_كالك_رانك_من_أول_ريتينيد_ديسباريتي_بيتوين": "hstrat.juxtaposition.calc_rank_of_first_retained_disparity_between",
    "هسترات_جينوم_ينسترومينتاتيون_ستراتوم_ورديريد_ستوريس_هيريديتاري_ستراتوم_ورديريد_ستور_قائمة": "hstrat.genome_instrumentation.stratum_ordered_stores.HereditaryStratumOrderedStoreList",
    "هسترات_جينوم_ينسترومينتاتيون_ستراتوم_ورديريد_ستوريس_هيريديتاري_ستراتوم_ورديريد_ستور_قائمة_تكرار_رانك_ديفيرينتيا_اضمم": "hstrat.genome_instrumentation.stratum_ordered_stores.HereditaryStratumOrderedStoreList.IterRankDifferentiaZip",
    "هسترات_جينوم_ينسترومينتاتيون_ستراتوم_ورديريد_ستوريس_هيريديتاري_ستراتوم_ورديريد_ستور_قائمة_تكرار_ريتينيد_رانكس": "hstrat.genome_instrumentation.stratum_ordered_stores.HereditaryStratumOrderedStoreList.IterRetainedRanks",
    "هسترات_جينوم_ينسترومينتاتيون_ستراتوم_ورديريد_ستوريس_هيريديتاري_ستراتوم_ورديريد_ستور_قائمة_تكرار_ريتينيد_ستراتا": "hstrat.genome_instrumentation.stratum_ordered_stores.HereditaryStratumOrderedStoreList.IterRetainedStrata",
    "هسترات_جينوم_ينسترومينتاتيون_ستراتوم_ورديريد_ستوريس_هيريديتاري_ستراتوم_ورديريد_ستور_قائمة_جلب_رانك_عند_كولومن_فهرس": "hstrat.genome_instrumentation.stratum_ordered_stores.HereditaryStratumOrderedStoreList.GetRankAtColumnIndex",
    "هسترات_جينوم_ينسترومينتاتيون_ستراتوم_ورديريد_ستوريس_هيريديتاري_ستراتوم_ورديريد_ستور_قائمة_جلب_ستراتوم_عند_كولومن_فهرس": "hstrat.genome_instrumentation.stratum_ordered_stores.HereditaryStratumOrderedStoreList.GetStratumAtColumnIndex",
    "هسترات_جينوم_ينسترومينتاتيون_ستراتوم_ورديريد_ستوريس_هيريديتاري_ستراتوم_ورديريد_ستور_قائمة_جلب_كولومن_فهرس_من_رانك": "hstrat.genome_instrumentation.stratum_ordered_stores.HereditaryStratumOrderedStoreList.GetColumnIndexOfRank",
    "هسترات_جينوم_ينسترومينتاتيون_ستراتوم_ورديريد_ستوريس_هيريديتاري_ستراتوم_ورديريد_ستور_قائمة_جلب_نوم_ستراتا_ريتينيد": "hstrat.genome_instrumentation.stratum_ordered_stores.HereditaryStratumOrderedStoreList.GetNumStrataRetained",
    "هسترات_جينوم_ينسترومينتاتيون_ستراتوم_ورديريد_ستوريس_هيريديتاري_ستراتوم_ورديريد_ستور_قائمة_ديبوسيت_ستراتوم": "hstrat.genome_instrumentation.stratum_ordered_stores.HereditaryStratumOrderedStoreList.DepositStratum",
    "هسترات_جينوم_ينسترومينتاتيون_ستراتوم_ورديريد_ستوريس_هيريديتاري_ستراتوم_ورديريد_ستور_قائمة_ديل_رانكس": "hstrat.genome_instrumentation.stratum_ordered_stores.HereditaryStratumOrderedStoreList.DelRanks",
    "هسترات_جينوم_ينسترومينتاتيون_ستراتوم_ورديريد_ستوريس_هيريديتاري_ستراتوم_ورديريد_ستور_قائمة_كلون": "hstrat.genome_instrumentation.stratum_ordered_stores.HereditaryStratumOrderedStoreList.Clone",
    "هسترات_جينوم_ينسترومينتاتيون_هيريديتاري_ستراتوم": "hstrat.genome_instrumentation.HereditaryStratum",
    "هسترات_جينوم_ينسترومينتاتيون_هيريديتاري_ستراتوم_جلب_انوتاتيون": "hstrat.genome_instrumentation.HereditaryStratum.GetAnnotation",
    "هسترات_جينوم_ينسترومينتاتيون_هيريديتاري_ستراتوم_جلب_ديبوسيتيون_رانك": "hstrat.genome_instrumentation.HereditaryStratum.GetDepositionRank",
    "هسترات_جينوم_ينسترومينتاتيون_هيريديتاري_ستراتوم_جلب_ديفيرينتيا": "hstrat.genome_instrumentation.HereditaryStratum.GetDifferentia",
    "هسترات_جينوم_ينسترومينتاتيون_هيريديتاري_ستراتيجرافيك_سورفاك": "hstrat.genome_instrumentation.HereditaryStratigraphicSurface",
    "هسترات_جينوم_ينسترومينتاتيون_هيريديتاري_ستراتيجرافيك_سورفاك_تكرار_رانك_ديفيرينتيا_اضمم": "hstrat.genome_instrumentation.HereditaryStratigraphicSurface.IterRankDifferentiaZip",
    "هسترات_جينوم_ينسترومينتاتيون_هيريديتاري_ستراتيجرافيك_سورفاك_تكرار_ريتينيد_ديفيرينتيا": "hstrat.genome_instrumentation.HereditaryStratigraphicSurface.IterRetainedDifferentia",
    "هسترات_جينوم_ينسترومينتاتيون_هيريديتاري_ستراتيجرافيك_سورفاك_تكرار_ريتينيد_رانكس": "hstrat.genome_instrumentation.HereditaryStratigraphicSurface.IterRetainedRanks",
    "هسترات_جينوم_ينسترومينتاتيون_هيريديتاري_ستراتيجرافيك_سورفاك_تكرار_ريتينيد_ستراتا": "hstrat.genome_instrumentation.HereditaryStratigraphicSurface.IterRetainedStrata",
    "هسترات_جينوم_ينسترومينتاتيون_هيريديتاري_ستراتيجرافيك_سورفاك_جلب_التالي_رانك": "hstrat.genome_instrumentation.HereditaryStratigraphicSurface.GetNextRank",
    "هسترات_جينوم_ينسترومينتاتيون_هيريديتاري_ستراتيجرافيك_سورفاك_جلب_رانك_عند_ستوراج_فهرس": "hstrat.genome_instrumentation.HereditaryStratigraphicSurface.GetRankAtStorageIndex",
    "هسترات_جينوم_ينسترومينتاتيون_هيريديتاري_ستراتيجرافيك_سورفاك_جلب_رانك_عند_كولومن_فهرس": "hstrat.genome_instrumentation.HereditaryStratigraphicSurface.GetRankAtColumnIndex",
    "هسترات_جينوم_ينسترومينتاتيون_هيريديتاري_ستراتيجرافيك_سورفاك_جلب_ستراتوم_ديفيرينتيا_بيت_ويدث": "hstrat.genome_instrumentation.HereditaryStratigraphicSurface.GetStratumDifferentiaBitWidth",
    "هسترات_جينوم_ينسترومينتاتيون_هيريديتاري_ستراتيجرافيك_سورفاك_جلب_ستراتوم_عند_رانك": "hstrat.genome_instrumentation.HereditaryStratigraphicSurface.GetStratumAtRank",
    "هسترات_جينوم_ينسترومينتاتيون_هيريديتاري_ستراتيجرافيك_سورفاك_جلب_ستراتوم_عند_كولومن_فهرس": "hstrat.genome_instrumentation.HereditaryStratigraphicSurface.GetStratumAtColumnIndex",
    "هسترات_جينوم_ينسترومينتاتيون_هيريديتاري_ستراتيجرافيك_سورفاك_جلب_ستوراج_فهرس_من_رانك": "hstrat.genome_instrumentation.HereditaryStratigraphicSurface.GetStorageIndexOfRank",
    "هسترات_جينوم_ينسترومينتاتيون_هيريديتاري_ستراتيجرافيك_سورفاك_جلب_كولومن_فهرس_من_رانك": "hstrat.genome_instrumentation.HereditaryStratigraphicSurface.GetColumnIndexOfRank",
    "هسترات_جينوم_ينسترومينتاتيون_هيريديتاري_ستراتيجرافيك_سورفاك_جلب_نوم_ديسكارديد_ستراتا": "hstrat.genome_instrumentation.HereditaryStratigraphicSurface.GetNumDiscardedStrata",
    "هسترات_جينوم_ينسترومينتاتيون_هيريديتاري_ستراتيجرافيك_سورفاك_جلب_نوم_ستراتا_ديبوسيتيد": "hstrat.genome_instrumentation.HereditaryStratigraphicSurface.GetNumStrataDeposited",
    "هسترات_جينوم_ينسترومينتاتيون_هيريديتاري_ستراتيجرافيك_سورفاك_جلب_نوم_ستراتا_ريتينيد": "hstrat.genome_instrumentation.HereditaryStratigraphicSurface.GetNumStrataRetained",
    "هسترات_جينوم_ينسترومينتاتيون_هيريديتاري_ستراتيجرافيك_سورفاك_ديبوسيت_ستراتا": "hstrat.genome_instrumentation.HereditaryStratigraphicSurface.DepositStrata",
    "هسترات_جينوم_ينسترومينتاتيون_هيريديتاري_ستراتيجرافيك_سورفاك_ديبوسيت_ستراتوم": "hstrat.genome_instrumentation.HereditaryStratigraphicSurface.DepositStratum",
    "هسترات_جينوم_ينسترومينتاتيون_هيريديتاري_ستراتيجرافيك_سورفاك_كلون": "hstrat.genome_instrumentation.HereditaryStratigraphicSurface.Clone",
    "هسترات_جينوم_ينسترومينتاتيون_هيريديتاري_ستراتيجرافيك_سورفاك_كلون_الترتيب_ديسيندانت": "hstrat.genome_instrumentation.HereditaryStratigraphicSurface.CloneNthDescendant",
    "هسترات_جينوم_ينسترومينتاتيون_هيريديتاري_ستراتيجرافيك_سورفاك_كلون_ديسيندانت": "hstrat.genome_instrumentation.HereditaryStratigraphicSurface.CloneDescendant",
    "هسترات_جينوم_ينسترومينتاتيون_هيريديتاري_ستراتيجرافيك_سورفاك_يملك_أي_انوتاتيونس": "hstrat.genome_instrumentation.HereditaryStratigraphicSurface.HasAnyAnnotations",
    "هسترات_جينوم_ينسترومينتاتيون_هيريديتاري_ستراتيجرافيك_سورفاك_يملك_ديسكارديد_ستراتا": "hstrat.genome_instrumentation.HereditaryStratigraphicSurface.HasDiscardedStrata",
    "هسترات_جينوم_ينسترومينتاتيون_هيريديتاري_ستراتيجرافيك_كولومن": "hstrat.genome_instrumentation.HereditaryStratigraphicColumn",
    "هسترات_جينوم_ينسترومينتاتيون_هيريديتاري_ستراتيجرافيك_كولومن_تكرار_رانك_ديفيرينتيا_اضمم": "hstrat.genome_instrumentation.HereditaryStratigraphicColumn.IterRankDifferentiaZip",
    "هسترات_جينوم_ينسترومينتاتيون_هيريديتاري_ستراتيجرافيك_كولومن_تكرار_ريتينيد_ديفيرينتيا": "hstrat.genome_instrumentation.HereditaryStratigraphicColumn.IterRetainedDifferentia",
    "هسترات_جينوم_ينسترومينتاتيون_هيريديتاري_ستراتيجرافيك_كولومن_تكرار_ريتينيد_رانكس": "hstrat.genome_instrumentation.HereditaryStratigraphicColumn.IterRetainedRanks",
    "هسترات_جينوم_ينسترومينتاتيون_هيريديتاري_ستراتيجرافيك_كولومن_تكرار_ريتينيد_ستراتا": "hstrat.genome_instrumentation.HereditaryStratigraphicColumn.IterRetainedStrata",
    "هسترات_جينوم_ينسترومينتاتيون_هيريديتاري_ستراتيجرافيك_كولومن_جلب_التالي_رانك": "hstrat.genome_instrumentation.HereditaryStratigraphicColumn.GetNextRank",
    "هسترات_جينوم_ينسترومينتاتيون_هيريديتاري_ستراتيجرافيك_كولومن_جلب_رانك_عند_كولومن_فهرس": "hstrat.genome_instrumentation.HereditaryStratigraphicColumn.GetRankAtColumnIndex",
    "هسترات_جينوم_ينسترومينتاتيون_هيريديتاري_ستراتيجرافيك_كولومن_جلب_ستراتوم_ديفيرينتيا_بيت_ويدث": "hstrat.genome_instrumentation.HereditaryStratigraphicColumn.GetStratumDifferentiaBitWidth",
    "هسترات_جينوم_ينسترومينتاتيون_هيريديتاري_ستراتيجرافيك_كولومن_جلب_ستراتوم_عند_رانك": "hstrat.genome_instrumentation.HereditaryStratigraphicColumn.GetStratumAtRank",
    "هسترات_جينوم_ينسترومينتاتيون_هيريديتاري_ستراتيجرافيك_كولومن_جلب_ستراتوم_عند_كولومن_فهرس": "hstrat.genome_instrumentation.HereditaryStratigraphicColumn.GetStratumAtColumnIndex",
    "هسترات_جينوم_ينسترومينتاتيون_هيريديتاري_ستراتيجرافيك_كولومن_جلب_كولومن_فهرس_من_رانك": "hstrat.genome_instrumentation.HereditaryStratigraphicColumn.GetColumnIndexOfRank",
    "هسترات_جينوم_ينسترومينتاتيون_هيريديتاري_ستراتيجرافيك_كولومن_جلب_نوم_ديسكارديد_ستراتا": "hstrat.genome_instrumentation.HereditaryStratigraphicColumn.GetNumDiscardedStrata",
    "هسترات_جينوم_ينسترومينتاتيون_هيريديتاري_ستراتيجرافيك_كولومن_جلب_نوم_ستراتا_ديبوسيتيد": "hstrat.genome_instrumentation.HereditaryStratigraphicColumn.GetNumStrataDeposited",
    "هسترات_جينوم_ينسترومينتاتيون_هيريديتاري_ستراتيجرافيك_كولومن_جلب_نوم_ستراتا_ريتينيد": "hstrat.genome_instrumentation.HereditaryStratigraphicColumn.GetNumStrataRetained",
    "هسترات_جينوم_ينسترومينتاتيون_هيريديتاري_ستراتيجرافيك_كولومن_ديبوسيت_ستراتا": "hstrat.genome_instrumentation.HereditaryStratigraphicColumn.DepositStrata",
    "هسترات_جينوم_ينسترومينتاتيون_هيريديتاري_ستراتيجرافيك_كولومن_ديبوسيت_ستراتوم": "hstrat.genome_instrumentation.HereditaryStratigraphicColumn.DepositStratum",
    "هسترات_جينوم_ينسترومينتاتيون_هيريديتاري_ستراتيجرافيك_كولومن_كالك_أدنى_يمبلاوسيبل_سبورياوس_كونسيكوتيف_ديفيرينتيا_كوليسيونس": "hstrat.genome_instrumentation.HereditaryStratigraphicColumn.CalcMinImplausibleSpuriousConsecutiveDifferentiaCollisions",
    "هسترات_جينوم_ينسترومينتاتيون_هيريديتاري_ستراتيجرافيك_كولومن_كالك_بروبابيليتي_ديفيرينتيا_كوليسيون": "hstrat.genome_instrumentation.HereditaryStratigraphicColumn.CalcProbabilityDifferentiaCollision",
    "هسترات_جينوم_ينسترومينتاتيون_هيريديتاري_ستراتيجرافيك_كولومن_كلون": "hstrat.genome_instrumentation.HereditaryStratigraphicColumn.Clone",
    "هسترات_جينوم_ينسترومينتاتيون_هيريديتاري_ستراتيجرافيك_كولومن_كلون_الترتيب_ديسيندانت": "hstrat.genome_instrumentation.HereditaryStratigraphicColumn.CloneNthDescendant",
    "هسترات_جينوم_ينسترومينتاتيون_هيريديتاري_ستراتيجرافيك_كولومن_كلون_ديسيندانت": "hstrat.genome_instrumentation.HereditaryStratigraphicColumn.CloneDescendant",
    "هسترات_جينوم_ينسترومينتاتيون_هيريديتاري_ستراتيجرافيك_كولومن_يملك_أي_انوتاتيونس": "hstrat.genome_instrumentation.HereditaryStratigraphicColumn.HasAnyAnnotations",
    "هسترات_جينوم_ينسترومينتاتيون_هيريديتاري_ستراتيجرافيك_كولومن_يملك_ديسكارديد_ستراتا": "hstrat.genome_instrumentation.HereditaryStratigraphicColumn.HasDiscardedStrata",
    "هسترات_ستراتوم_ريتينتيون_ستراتيجي_ستراتوم_ريتينتيون_الجوريثمس_بيرفيكت_ريسولوتيون_الجو_بوليسي": "hstrat.stratum_retention_strategy.stratum_retention_algorithms.perfect_resolution_algo.Policy",
    "هسترات_ستراتوم_ريتينتيون_ستراتيجي_ستراتوم_ريتينتيون_الجوريثمس_بيرفيكت_ريسولوتيون_الجو_بوليسي_جلب_سبيك": "hstrat.stratum_retention_strategy.stratum_retention_algorithms.perfect_resolution_algo.Policy.GetSpec",
    "هسترات_ستراتوم_ريتينتيون_ستراتيجي_ستراتوم_ريتينتيون_الجوريثمس_بيرفيكت_ريسولوتيون_الجو_بوليسي_جلب_يفال_كتور": "hstrat.stratum_retention_strategy.stratum_retention_algorithms.perfect_resolution_algo.Policy.GetEvalCtor",
    "هسترات_ستراتوم_ريتينتيون_ستراتيجي_ستراتوم_ريتينتيون_الجوريثمس_بيرفيكت_ريسولوتيون_الجو_بوليسي_ويثاوت_كالك_رانك_عند_كولومن_فهرس": "hstrat.stratum_retention_strategy.stratum_retention_algorithms.perfect_resolution_algo.Policy.WithoutCalcRankAtColumnIndex",
    "هسترات_ستراتوم_ريتينتيون_ستراتيجي_ستراتوم_ريتينتيون_الجوريثمس_جيوم_تسلسل_الترتيب_روت_الجو_بوليسي": "hstrat.stratum_retention_strategy.stratum_retention_algorithms.geom_seq_nth_root_algo.Policy",
    "هسترات_ستراتوم_ريتينتيون_ستراتيجي_ستراتوم_ريتينتيون_الجوريثمس_جيوم_تسلسل_الترتيب_روت_الجو_بوليسي_جلب_سبيك": "hstrat.stratum_retention_strategy.stratum_retention_algorithms.geom_seq_nth_root_algo.Policy.GetSpec",
    "هسترات_ستراتوم_ريتينتيون_ستراتيجي_ستراتوم_ريتينتيون_الجوريثمس_جيوم_تسلسل_الترتيب_روت_الجو_بوليسي_جلب_يفال_كتور": "hstrat.stratum_retention_strategy.stratum_retention_algorithms.geom_seq_nth_root_algo.Policy.GetEvalCtor",
    "هسترات_ستراتوم_ريتينتيون_ستراتيجي_ستراتوم_ريتينتيون_الجوريثمس_جيوم_تسلسل_الترتيب_روت_الجو_بوليسي_ويثاوت_كالك_رانك_عند_كولومن_فهرس": "hstrat.stratum_retention_strategy.stratum_retention_algorithms.geom_seq_nth_root_algo.Policy.WithoutCalcRankAtColumnIndex",
    "هسترات_ستراتوم_ريتينتيون_ستراتيجي_ستراتوم_ريتينتيون_الجوريثمس_ريسينسي_بروبورتيونال_ريسولوتيون_الجو_بوليسي": "hstrat.stratum_retention_strategy.stratum_retention_algorithms.recency_proportional_resolution_algo.Policy",
    "هسترات_ستراتوم_ريتينتيون_ستراتيجي_ستراتوم_ريتينتيون_الجوريثمس_ريسينسي_بروبورتيونال_ريسولوتيون_الجو_بوليسي_جلب_سبيك": "hstrat.stratum_retention_strategy.stratum_retention_algorithms.recency_proportional_resolution_algo.Policy.GetSpec",
    "هسترات_ستراتوم_ريتينتيون_ستراتيجي_ستراتوم_ريتينتيون_الجوريثمس_ريسينسي_بروبورتيونال_ريسولوتيون_الجو_بوليسي_جلب_يفال_كتور": "hstrat.stratum_retention_strategy.stratum_retention_algorithms.recency_proportional_resolution_algo.Policy.GetEvalCtor",
    "هسترات_ستراتوم_ريتينتيون_ستراتيجي_ستراتوم_ريتينتيون_الجوريثمس_ريسينسي_بروبورتيونال_ريسولوتيون_الجو_بوليسي_ويثاوت_كالك_رانك_عند_كولومن_فهرس": "hstrat.stratum_retention_strategy.stratum_retention_algorithms.recency_proportional_resolution_algo.Policy.WithoutCalcRankAtColumnIndex",
    "هسترات_سيرياليزاتيون_سورف_إلى_هيكس": "hstrat.serialization.surf_to_hex",
    "هسترات_سيرياليزاتيون_سورف_فروم_هيكس": "hstrat.serialization.surf_from_hex",
    "هسترات_فروزين_ينسترومينتاتيون_هيريديتاري_ستراتيجرافيك_سبيسيمين": "hstrat.frozen_instrumentation.HereditaryStratigraphicSpecimen",
    "هسترات_فروزين_ينسترومينتاتيون_هيريديتاري_ستراتيجرافيك_سبيسيمين_تكرار_رانك_ديفيرينتيا_اضمم": "hstrat.frozen_instrumentation.HereditaryStratigraphicSpecimen.IterRankDifferentiaZip",
    "هسترات_فروزين_ينسترومينتاتيون_هيريديتاري_ستراتيجرافيك_سبيسيمين_تكرار_ريتينيد_ديفيرينتيا": "hstrat.frozen_instrumentation.HereditaryStratigraphicSpecimen.IterRetainedDifferentia",
    "هسترات_فروزين_ينسترومينتاتيون_هيريديتاري_ستراتيجرافيك_سبيسيمين_تكرار_ريتينيد_رانكس": "hstrat.frozen_instrumentation.HereditaryStratigraphicSpecimen.IterRetainedRanks",
    "هسترات_فروزين_ينسترومينتاتيون_هيريديتاري_ستراتيجرافيك_سبيسيمين_جلب_التالي_رانك": "hstrat.frozen_instrumentation.HereditaryStratigraphicSpecimen.GetNextRank",
    "هسترات_فروزين_ينسترومينتاتيون_هيريديتاري_ستراتيجرافيك_سبيسيمين_جلب_بيانات": "hstrat.frozen_instrumentation.HereditaryStratigraphicSpecimen.GetData",
    "هسترات_فروزين_ينسترومينتاتيون_هيريديتاري_ستراتيجرافيك_سبيسيمين_جلب_ديفيرينتيا_فالس": "hstrat.frozen_instrumentation.HereditaryStratigraphicSpecimen.GetDifferentiaVals",
    "هسترات_فروزين_ينسترومينتاتيون_هيريديتاري_ستراتيجرافيك_سبيسيمين_جلب_رانك_عند_كولومن_فهرس": "hstrat.frozen_instrumentation.HereditaryStratigraphicSpecimen.GetRankAtColumnIndex",
    "هسترات_فروزين_ينسترومينتاتيون_هيريديتاري_ستراتيجرافيك_سبيسيمين_جلب_رانك_فهرس": "hstrat.frozen_instrumentation.HereditaryStratigraphicSpecimen.GetRankIndex",
    "هسترات_فروزين_ينسترومينتاتيون_هيريديتاري_ستراتيجرافيك_سبيسيمين_جلب_ستراتوم_ديفيرينتيا_بيت_ويدث": "hstrat.frozen_instrumentation.HereditaryStratigraphicSpecimen.GetStratumDifferentiaBitWidth",
    "هسترات_فروزين_ينسترومينتاتيون_هيريديتاري_ستراتيجرافيك_سبيسيمين_جلب_نوم_ديسكارديد_ستراتا": "hstrat.frozen_instrumentation.HereditaryStratigraphicSpecimen.GetNumDiscardedStrata",
    "هسترات_فروزين_ينسترومينتاتيون_هيريديتاري_ستراتيجرافيك_سبيسيمين_جلب_نوم_ستراتا_ديبوسيتيد": "hstrat.frozen_instrumentation.HereditaryStratigraphicSpecimen.GetNumStrataDeposited",
    "هسترات_فروزين_ينسترومينتاتيون_هيريديتاري_ستراتيجرافيك_سبيسيمين_جلب_نوم_ستراتا_ريتينيد": "hstrat.frozen_instrumentation.HereditaryStratigraphicSpecimen.GetNumStrataRetained",
    "هسترات_فروزين_ينسترومينتاتيون_هيريديتاري_ستراتيجرافيك_سبيسيمين_يملك_ديسكارديد_ستراتا": "hstrat.frozen_instrumentation.HereditaryStratigraphicSpecimen.HasDiscardedStrata",
    "هسترات_فيلوجينيتيك_ينفيرينك_بريورس_اربيتراري_بريور": "hstrat.phylogenetic_inference.priors.ArbitraryPrior",
    "هسترات_فيلوجينيتيك_ينفيرينك_بريورس_اربيتراري_بريور_عينة_ينتيرفال_كونديتيونيد_قيمة": "hstrat.phylogenetic_inference.priors.ArbitraryPrior.SampleIntervalConditionedValue",
    "هسترات_فيلوجينيتيك_ينفيرينك_بريورس_اربيتراري_بريور_كالك_ينتيرفال_بروبابيليتي_بروكسي": "hstrat.phylogenetic_inference.priors.ArbitraryPrior.CalcIntervalProbabilityProxy",
    "هسترات_فيلوجينيتيك_ينفيرينك_بريورس_اربيتراري_بريور_كالك_ينتيرفال_كونديتيونيد_متوسط": "hstrat.phylogenetic_inference.priors.ArbitraryPrior.CalcIntervalConditionedMean",
    "هسترات_فيلوجينيتيك_ينفيرينك_بريورس_ونيفورم_بريور": "hstrat.phylogenetic_inference.priors.UniformPrior",
    "هسترات_فيلوجينيتيك_ينفيرينك_بريورس_ونيفورم_بريور_عينة_ينتيرفال_كونديتيونيد_قيمة": "hstrat.phylogenetic_inference.priors.UniformPrior.SampleIntervalConditionedValue",
    "هسترات_فيلوجينيتيك_ينفيرينك_بريورس_ونيفورم_بريور_كالك_ينتيرفال_بروبابيليتي_بروكسي": "hstrat.phylogenetic_inference.priors.UniformPrior.CalcIntervalProbabilityProxy",
    "هسترات_فيلوجينيتيك_ينفيرينك_بريورس_ونيفورم_بريور_كالك_ينتيرفال_كونديتيونيد_متوسط": "hstrat.phylogenetic_inference.priors.UniformPrior.CalcIntervalConditionedMean",
    "هسترات_فيلوجينيتيك_ينفيرينك_بوبولاتيون_بويلد_ديستانك_ماتريكس_بيوبيثون": "hstrat.phylogenetic_inference.population.build_distance_matrix_biopython",
    "هسترات_فيلوجينيتيك_ينفيرينك_بيرويس_يستيمات_باتريستيك_ديستانك_بيتوين": "hstrat.phylogenetic_inference.pairwise.estimate_patristic_distance_between",
}

HSTRAT_CONSTS = {
}

IMPORT_MODULES = ['hstrat', 'hstrat.frozen_instrumentation', 'hstrat.genome_instrumentation', 'hstrat.genome_instrumentation.stratum_ordered_stores', 'hstrat.juxtaposition', 'hstrat.phylogenetic_inference.pairwise', 'hstrat.phylogenetic_inference.population', 'hstrat.phylogenetic_inference.priors', 'hstrat.serialization', 'hstrat.stratum_retention_strategy.stratum_retention_algorithms.geom_seq_nth_root_algo', 'hstrat.stratum_retention_strategy.stratum_retention_algorithms.perfect_resolution_algo', 'hstrat.stratum_retention_strategy.stratum_retention_algorithms.recency_proportional_resolution_algo', 'hstrat.test_drive.descend_template_phylogeny_', 'hstrat.test_drive.perfect_tracking']
IMPORT_CHECK = r"(?<![\w.])(?:hstrat)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

HSTRAT_HELP = [
    "# hstrat - مكتبة hstrat للغة APL",
]

_HSTRAT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _hstrat_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in HSTRAT_CONSTS:
        return HSTRAT_CONSTS[word]
    if word in HSTRAT_FUNCS:
        return HSTRAT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def HSTRAT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _HSTRAT_TOKEN.sub(_hstrat_replace, text)
