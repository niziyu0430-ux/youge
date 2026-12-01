"""东方流星谭 Steam Windows 正式版逐题核源题包。."""

from question_authoring import SIGNALS


def source(key, title, url, detail, limit, kind='official_product'):
    return dict(id=f'SHOOTINGSTAR_{key}', title=title, url=url, supports=[detail], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source("STEAM", "发行商 Steam 简中商店",
           "https://store.steampowered.com/app/1299420/?l=schinese",
           "2020 正式发布，Windows 简中；魔理沙是飞行主角，人间之里是基地，可与角色对话、开发装备，游戏记录任务次目标。",
           "Steam App 1299420 正式本体"),
    source("NEWS", "星屑ラボラトリー正式更新公告",
           "https://steamcommunity.com/app/1299420/allnews/?l=tchinese",
           "转免费但内容未变；2.0 重做首任务教学、云层、加入任务拍照与画质选项；3.0 加入守矢神社路、地下火山和熔岩洞窟，增补东风谷早苗、灵乌路空及山麓据点。",
           "Steam App 1299420 的历史正式更新"),
    source("API", "星屑ラボラトリー官方更新 1.3 与进阶关说明",
           "https://api.steampowered.com/ISteamNews/GetNewsForApp/v2/?appid=1299420&count=30&maxlength=0&feeds=steam_community_announcements",
           "1.3 公告对应河城荷取、山麓 BGM 和集会所限配任务；进阶关公告指出人间之里结局后出现黄色对话图标并打开新任务。",
           "gid 3978319116853880371、3384966595869871156"),
    source("PLAY", "同 App Steam 简中玩家完整报告",
           "https://store.steampowered.com/app/1299420/Touhou__Shooting_Star/?curator_clanid=33626473&l=schinese#app_reviews_hash",
           "爱の鉴赏家实玩报道核对流星碎片、人间之里立绘与 BGM 日记、不同开发品和可换衣装；当前公开版以开发商更新为优先。",
           "Steam App 1299420 实玩", "firsthand"),
]


GROUPS = [
    ("start", "首个任务或进村时选择自己的起步", [
        ("firstquest", "第一个任务教你在空中转向。接下来先做什么？",
         [("再飞一圈，把视角转顺", "t"), ("跟着任务往下走", "q")], "NEWS"),
        ("humanvillage", "进人间之里后，接任务前想再做点什么？",
         [("找位居民说说话", "r"), ("看看村里这条路还通到哪", "w")], "STEAM"),
        ("graphic", "首关云层飞过时，你觉得画面有点卡。怎么处理？",
         [("调低画质，让移动顺一点", "management_status_review"), ("先按刚才的设置玩完这一次", "q")], "NEWS"),
    ]),
    ("subgoal", "一场任务同时有多项进度可追", [
        ("timeorcard", "任务上还有计时和收齐符卡。你挑哪项重打？",
         [("试着把时间再缩短", "k"), ("逐张去收剩的符卡", "c")], "STEAM"),
        ("clearornodamage", "普通任务已经过了，就差没拿到无伤。你接下来做什么？",
         [("再飞一遍，看看哪段最容易碰到弹幕", "t"), ("带着现有记录开新任务", "q")], "STEAM"),
        ("readorready", "第一次看任务单，主目标下还有额外条件。你会怎么选？",
         [("读完这些条件再出发", "p"), ("先玩一遍，回来再按记录挑目标", "f")], "STEAM"),
    ]),
    ("materials", "用零散素材开发一套自己想玩的搭配", [
        ("armorcard", "素材只够先做一样。魔理沙先做新防具还是新符卡？",
         [("先做防具，试试这个搭配", "b"), ("先做符卡，看看弹幕变成什么样", "i")], "STEAM"),
        ("sameitem", "新做出的两件同类装备效果不同。你想怎么比较？",
         [("把说明并排看，挑合手的", "b"), ("各带去打一小段，凭手感选", "f")], "PLAY"),
        ("nextmaterials", "新符卡还缺一份材料。这次上线先玩什么？",
         [("回熟悉的任务把缺的补齐", "c"), ("先用原来的装备，去接没玩过的任务", "w")], "STEAM"),
    ]),
    ("camera", "在任务中选择留下画面还是继续", [
        ("firstcloud", "飞到一片很亮的云前，任务中能开拍照模式。此时做什么？",
         [("停下来给魔理沙拍一张", "game_recording"), ("顺着这片云继续往前飞", "w")], "NEWS"),
        ("skyline", "刚开始练飞，空中能从不同方向看幻想乡。你先试哪种？",
         [("转个视角，把景物看清楚", "a"), ("沿现在的朝向练一段转弯", "t")], "STEAM"),
        ("dresses", "已经换上刚开的衣装。下一次进任务你想先做什么？",
         [("找个开阔的地方看它飞起来的样子", "a"), ("穿着它照常做第一个任务目标", "q")], "NEWS"),
    ]),
    ("diary", "在基地逛日记、和居民聊或出任务", [
        ("diaryillustration", "村里的日记多了一张立绘。你会怎么做？",
         [("翻开看看刚开的是谁", "c"), ("记着有新页，先去接任务", "q")], "PLAY"),
        ("bgmorperson", "回人间之里，想再听上一关的曲子，旁边也有人能聊。选哪边？",
         [("先翻日记找那首曲子", "a"), ("先和村里的人说话", "r")], "PLAY"),
        ("dispatchorstroll", "人间之里的出发路线已经走熟了。这趟回村做什么？",
         [("按惯例出发，把手上的任务做完", "q"), ("拐个弯，看看还有谁没说过话", "w")], "STEAM"),
    ]),
    ("newquest", "选择深入可选任务或留在熟悉难度", [
        ("limitedhall", "集会所挑战限制装备成本。现在的配装超了，怎么办？",
         [("在任务板旁改一套能进的", "b"), ("穿原来的装备去做普通任务", "pace_flexible")], "API"),
        ("yellowtalk", "结局后，人间之里有人头上出现黄色气泡。你会？",
         [("跑过去聊，看看开了什么任务", "w"), ("先回顾已打完的任务记录", "management_status_review")], "API"),
        ("failedtarget", "普通任务过了，结果有一处没勾上。你留意什么？",
         [("看看缺的是什么，下一局冲这一项", "p"), ("先试另一个普通任务", "q")], "STEAM"),
    ]),
    ("routes", "在已有任务和新地图之间分配时间", [
        ("shrineorunderground", "剧情说流星的力量可能在地下。你接下来最想做什么？",
         [("顺着剧情进地下，看看流星怎么回事", "s"), ("多看看已到过的守矢神社路", "w")], "NEWS"),
        ("nitorilane", "打过荷取后，想再回妖怪之山山麓。你为了什么去？",
         [("再听一遍山麓的曲子", "a"), ("练练之前没掌握的那段飞行", "t")], "API"),
        ("mysterytime", "在人间之里聊到了流星碎片。先去哪里？",
         [("接任务，接着查碎片", "s"), ("在附近再问一位居民", "r")], "PLAY"),
    ]),
    ("spellstage", "给一趟空战选择具体的练习方向", [
        ("cardclose", "首领亮出符卡，你想先弄懂什么？",
         [("先看三维弹幕从哪几层绕过来", "p"), ("盯着这张符卡的取得进度", "c")], "STEAM"),
        ("sanaefacing", "见到东风谷早苗后，你更想怎么花一次重玩机会？",
         [("重新体验见面的任务剧情", "r"), ("把第一次没看清的弹幕图案看清楚", "f")], "NEWS"),
        ("flightdepth", "普通关的弹幕从不同高度过来。你想先练哪种移动？",
         [("多试试上下变换高度", "t"), ("先保持熟悉的高度，练转向", "i")], "STEAM"),
    ]),
    ("remembermotion", "回想飞行或弹幕最抓住注意力的细节", [
        ("cloudremember", "回想首个任务，什么更容易想起来？",
         [("魔理沙转身时，镜头扫过的云", "a"), ("自己终于会转向的那一下", "t")], "NEWS"),
        ("patternremember", "回想一张拿到的首领符卡，你更记得什么？",
         [("立体弹幕张开时的图案", "a"), ("认出哪边是空隙的瞬间", "p")], "STEAM"),
        ("clothesremember", "回想魔理沙换了衣装后，你最想再看什么？",
         [("她穿这件衣服飞起来的样子", "a"), ("这回还能开出哪些款式", "c")], "NEWS"),
    ]),
    ("rememberpeople", "回顾剧情和人物让自己记住的东西", [
        ("basevillage", "回想人间之里，你会先想起哪里？",
         [("一处常去接任务的地方", "navigation_information_review"), ("某个住在村里、聊过天的人", "r")], "STEAM"),
        ("marisaandrew", "记得魔理沙和灵梦在山麓建据点那段吗？你更记得什么？",
         [("她们怎么一起追查这次异变", "s"), ("据点放在妖怪之山旁边", "w")], "NEWS"),
        ("memo", "翻过村里的日记后，什么回味得久？",
         [("某张解锁的角色立绘", "r"), ("某段听一遍就记住的 BGM", "a")], "PLAY"),
    ]),
    ("rememberreward", "回顾游戏内的结果带来了什么感受", [
        ("reviewcheck", "结算多了一个次目标勾。你更喜欢哪种感觉？",
         [("知道自己又完成了一项", "c"), ("对照上次，看出自己进步在哪", "f")], "STEAM"),
        ("rewardcraft", "拿到想要的材料后，哪个瞬间更有意思？",
         [("做出一张之前没用过的符卡", "i"), ("把新防具放进熟悉的一套装备", "b")], "STEAM"),
        ("regularnext", "看着一页普通任务记录，哪项最值得回想？",
         [("那一次时间比自己预期好", "k"), ("那一关的空中景色很特别", "w")], "STEAM"),
    ]),
    ("rememberworld", "回顾愿意再回幻想乡的原因", [
        ("moriya", "回想守矢神社路通向地下的那段，你更想重看什么？",
         [("两处地图的场景变化", "w"), ("两人发现力量来自地下的过程", "s")], "NEWS"),
        ("landing", "回想一次任务后回人间之里，哪个环节最放松？",
         [("和路过的居民聊两句", "h"), ("坐下来看看刚开了哪些日记页", "c")], "PLAY"),
        ("mainhero", "如果再打开这款游戏，你最想找回哪种体验？",
         [("操纵魔理沙自由飞一段", "t"), ("再听到幻想乡里熟悉的人讲自己的事", "r")], "STEAM"),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'SHOOTINGSTARS{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (index + number) % 2 == 0:
            options = options[::-1]
        variants.append(dict(
            id=f'{slot_id}.{suffix}', scene=label, text=prompt,
            question_type='situational_action' if number <= 8 else 'experience_reflection',
            source_ids=[f'SHOOTINGSTAR_{ref}' for ref in references.split()], modes=[],
            options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                     for i, (option, signal) in enumerate(options)], design_purpose=purpose,
            interpretation_boundary="Steam App 1299420。飞行主角为雾雨魔理沙，灵梦等在村里和剧情中出现；额外任务、衣装或通关要求只对已经玩到的玩家适用，不要求联网榜单。"))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(
    id="touhoushootingstarsteam", title="东方流星谭", game_ids=["steam-1299420"],
    scope="星屑ラボラトリー的 Windows 正式单人版，包括已转免费且内容不变的本体、实际发布的 2.0/3.0 内容及基础剧情和任务。",
    author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
    player_trial='not_performed', status='released_exploratory',
    editorial_notes=[
        "任务可设时间、符卡和无伤等次目标，问卷中每题只问一种选择，不假定所有关卡目标一样。",
        "每个题位有首个任务、人间之里或普通关卡可替换的情境。",
    ],
    modes=[dict(id='default', label="东方流星谭 · Steam Windows", initial_variants={})],
    slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)],
)]
