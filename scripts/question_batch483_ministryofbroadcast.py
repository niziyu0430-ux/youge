from question_authoring import SIGNALS, pack


PREFIX = "TV483"


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference("store", "开发商 Steam 官方简中页面", "https://store.steampowered.com/app/874040/Ministry_of_Broadcast/?l=schinese", "official_store", "Windows 发售、翻墙秀、迷墙、橘发主角、嵌入场景信息与找鞋。", "引用游戏规则，不当现实情境。"),
    reference("version", "Steam Windows 发行分支", "https://steamdb.info/app/874040/depots/", "community_reference", "Windows 正式 public Build 4904803。", "不依赖 beta。"),
    reference("launch", "制作组原版启动公告", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/2609208878379803494", "official_documentation", "分开的家庭与电视节目，在 PC 正式发行。", "不引入他平台模式。"),
    reference("mode", "制作组故事难度发布公告", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/4654976078204840639", "official_documentation", "正常/简单、故事模式关卡谜题一致、两类都有鞋和对白，新空闲动画。", "不采用未核实成就条件。"),
    reference("patch", "制作组检查点与画面公告", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/2579939377831725309", "official_documentation", "章节画面、检查点、雪地与冰面、小平台、Steam 截图和存档。", "只问游戏内恢复和观察。"),
    reference("rewind", "制作组回退菜单与设置", "https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/2582187916851058462", "official_documentation", "回退菜单可解锁检查点、全屏切换。", "不声称多存档可自由独立创建。"),
    reference("guide", "Windows 实玩成就和鞋子指南", "https://steamcommunity.com/sharedfiles/filedetails/?id=2774471487", "firsthand_gameplay", "暂停计数、冻水边第一双鞋、通风管的鞋、吊车咖啡、娜塔莎房间、飞艇、壁画、黄色潜艇和第四结局。", "只取像素地图、对象、单机回退和故事，不写危险现实过程。"),
    reference("snow", "官方游戏画面：第一天风雪", "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/874040/ss_a373e0a8d5e7486654c4e36e5aa25ddcb0f6c9a6.1920x1080.jpg", "official_documentation", "雪、路灯、游戏构图。", "不讨论现实过关或规避监视。"),
    reference("platform", "官方游戏画面：移动平台", "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/874040/ss_4719c09328894b37820fdc9497fdde244a47a879.1920x1080.jpg", "official_documentation", "屏幕内方块平台与吊起来的钢架。", "仅像素平台。"),
    reference("screen", "官方游戏画面：片场屏幕", "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/874040/ss_929bfa34f115edc7c09beea3ea50265cee9a0e99.1920x1080.jpg", "official_documentation", "雪夜播放主角头像的大屏和旁边参赛人。", "只作背景和彩色细节。"),
    reference("sign", "官方游戏画面：箭头和水道", "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/874040/ss_8a543e98a35ee520d4b40ce4e50774426367d043.1920x1080.jpg", "official_documentation", "墙上的带箭头标牌和像素人物台词。", "不把标牌当真实操作指南。"),
    reference("roof", "官方游戏画面：乌鸦飞过屋顶", "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/874040/ss_231ce07132d956a2071af357b546d7bf4286cbfa.1920x1080.jpg", "official_documentation", "粉色天空、乌鸦、门口字幕指示。", "仅虚构像素画面。"),
    reference("two", "官方游戏画面：写着 2 的房间", "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/874040/ss_cc10ca9e882ef06a858006f4d49b3a185ab8622c.1920x1080.jpg", "official_documentation", "墙上数字和宣传画、等在房间的人。", "仅视觉观察。"),
    reference("gear", "官方游戏画面：架子与吊钩", "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/874040/ss_0c09cd1a7773a6aeffe9496f9611499ed028087d.1920x1080.jpg", "official_documentation", "暗房起重设施、灯具和地面推摆物。", "不写任何现实工业方法。"),
    reference("talk", "官方游戏画面：小房间里谈话", "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/874040/ss_f538e71f2cd953e31709c7022abdddea617b149f.1920x1080.jpg", "official_documentation", "被深色包围的亮房间，正进行谈话，墙上有像素海报。", "不猜字幕触发条件。"),
]


SLOTS = [
    ("开演前按什么难度", "以实际在开局和设置出现的选项衡量侧重。", [
        ("开新一轮时，游戏让你选正常还是简单。你先试哪档？", "mode",
         [("先用正常，多感受平台手感", "t"), ("先用简单，把翻墙秀看下去", "s")]),
        ("冰面上的平台过起来费劲。下一次开新流程，你会怎么选？", "patch mode",
         [("留在正常难度练一练", "t"), ("选简单，先看后面的场景", "w")]),
        ("一进片场画面就显得太小，你打算先做什么？", "screen rewind",
         [("去设置换成全屏再看", "y"), ("先试着玩过雪地第一段", "g")]),
    ]),
    ("环境里哪里有提示", "具体墙字和画面区别读线索与尝试行动。", [
        ("墙上有一块带箭头的牌，眼前也能接着走。你先做什么？", "store sign",
         [("停一下，把箭头看清楚", "p"), ("沿着眼下的平台先走几步", "w")]),
        ("走进写着“2”的房间，你注意到墙上有海报。先看哪边？", "two store",
         [("先看看号码和海报是不是提示", "p"), ("先听听屋里等着的人说什么", "o")]),
        ("雪里亮着大屏，还站着几个人。你会先看什么？", "screen store",
         [("停下来看看屏上为什么是那张脸", "s"), ("先看看还有哪段场景能走", "w")]),
    ]),
    ("找鞋还是开下一段", "用实际早期藏鞋位置和计数作取舍。", [
        ("刚过冻住的水洼，看见有双鞋。你会怎么走？", "guide patch",
         [("先过去试一下这双鞋", "c"), ("先往下一块屏幕走", "g")]),
        ("第一天的通风管里有鞋，主角只能在下面说两句。你会做什么？", "guide",
         [("听完那句，再找附近的路", "h"), ("继续正路，找别处能拿到的鞋", "c")]),
        ("暂停页上鞋子数没加，你又刚试过一双。你准备怎么做？", "guide mode",
         [("回头确认刚才有没有收录", "p"), ("先往下玩，不把鞋当必做的事", "q")]),
    ]),
    ("道具来之前先观察什么", "用虚构正常平台操作和可见图面形成行动。", [
        ("面前是工地里的悬空平台，还没到适合起跳的位置。你怎么试？", "platform store",
         [("先看平台和落脚点再动", "p"), ("先试一次，失败了从检查点再来", "i")]),
        ("你站到可移动的小箱子旁。你急着往下走吗？", "store patch",
         [("先试试挪箱子后哪里能落脚", "b"), ("先看还能不能从旁边那段走", "w")]),
        ("室内有吊架和道具，提示也写在场景里。你先找什么？", "gear store",
         [("先顺着墙面找标记", "p"), ("先确认眼前平台会怎么动", "i")]),
    ]),
    ("多看一段角色的事", "用早期科学家、对话、第三天乌鸦形成不同节奏。", [
        ("第一天经过吊车那区，科学家在喝咖啡。你会停一下吗？", "guide",
         [("想看看这段短戏会怎么演", "h"), ("先往前找下一段路", "g")]),
        ("第二天刚见到娜塔莎。房间里还有鞋，你先留意什么？", "guide",
         [("先看看她这段故事说了什么", "o"), ("先把这双鞋记在收藏里", "c")]),
        ("第三天的梦里，乌鸦开始给提示。你怎么接？", "guide roof",
         [("听完这一句，再照它说的试", "o"), ("先看自己有没有读懂这间屋的布置", "p")]),
    ]),
    ("回退从哪个点", "用官方检查点与实玩经验比一次精练和重看。", [
        ("在第一天错过冻水洼旁的鞋。回退菜单打开时，你先做什么？", "guide rewind",
         [("回到最近的检查点补鞋", "c"), ("别重来，接着看当天的节目", "g")]),
        ("过完一天才发现漏了几个场景。你会怎么回去？", "guide rewind patch",
         [("从最近的检查点补看", "y"), ("从当天前面重新走一趟", "t")]),
        ("想重新听到第三天的一段壁画。你怎么选回退位置？", "guide rewind",
         [("从靠近它的位置接着走", "y"), ("从整段前面开始，连旁边的也看了", "s")]),
    ]),
    ("藏着的细节看不看全", "用确切隐藏收藏和早期场景提供多种探索。", [
        ("第三天碰到第一面能听故事的壁画。你准备怎么处理？", "guide",
         [("停下来，把第一段听完", "s"), ("先把附近能互动的地方找齐", "w")]),
        ("第四天看到黄色潜艇这一处。你接下来想做什么？", "guide",
         [("走近看看这处有什么", "w"), ("先把往下的节目接着看", "q")]),
        ("当天还有一个片段没看完，乌鸦从屋顶飞过去了。你怎么安排？", "roof store",
         [("停一下看看乌鸦和屋顶", "a"), ("直接推进，等下一段再见它", "g")]),
    ]),
    ("在什么时候暂停", "依实际拍摄、暂停计数及收集式结尾比较。", [
        ("第一天的风雪场景刚变暗。你想先用哪个功能？", "snow screen patch",
         [("截下这幕自己喜欢的像素画面", "a"), ("继续玩，等一集结束再停", "g")]),
        ("鞋子已经收了几双。停在暂停页，你先做什么？", "guide",
         [("先看一眼左下鞋子数", "c"), ("直接继续这一段", "f")]),
        ("知道多找鞋会影响结尾。你打算先怎么安排？", "guide store",
         [("回去多找几双，再接着看", "c"), ("把这趟按原路线走完", "r")]),
    ]),
    ("记得片场是什么颜色", "用游戏截图识别贴近原作的视觉回忆。", [
        ("回想第一天，你本能地记得哪幅画？", "snow screen",
         [("风雪里亮着路灯", "a"), ("大屏播出主角那张橘色的脸", "s")]),
        ("墙上的线索，你第一次记得最熟的是哪个？", "two sign store",
         [("墙上醒目的房间编号", "y"), ("相比画面很小的箭头牌", "p")]),
        ("游戏那种没有满屏数字和地图的画面，你最记得什么？", "roof talk store",
         [("粉色屋顶能直接看到乌鸦", "a"), ("整块暗色里只有谈话房间亮着", "s")]),
    ]),
    ("哪件小事想再聊", "以明确角色与场面考察角色、日常、拟物感。", [
        ("想起吊车旁的咖啡时间，哪部分最有记忆点？", "guide gear",
         [("这时候还有人照常喝咖啡", "h"), ("那块场景的吊架和灯", "a")]),
        ("第二天那一段，你会先说自己记得什么？", "guide",
         [("娜塔莎所在的房间", "o"), ("第一次见到那么大的飞艇", "a")]),
        ("你更容易记着乌鸦出现在哪一幕？", "guide roof",
         [("飞过粉色天空下的屋顶", "a"), ("第三天梦里开口给提示", "s")]),
    ]),
    ("回忆自己怎么过来的", "用对应现场、收藏与检查点各自反观实际经验。", [
        ("第一次觉得自己开始找对路，你比较记得哪种体验？", "sign platform store",
         [("读懂墙面线索就知道往下去哪", "p"), ("试几次后摸熟了像素平台", "t")]),
        ("想到第一双鞋，最有印象的是什么？", "guide",
         [("原来冻水边角上还能找到鞋", "w"), ("暂停页第一次显示自己已收集", "c")]),
        ("回退过一幕以后，你更记得自己在哪花了时间？", "guide rewind",
         [("回到最近检查点练一小段", "t"), ("又听一遍路过时漏掉的故事", "s")]),
    ]),
    ("回看这档节目", "有早期也有靠后的回顾，区分听故事、画面、行动。", [
        ("节目开头讲为什么要参加翻墙秀。你更记住哪点？", "store launch",
         [("橘发主角就想重新见到家人", "o"), ("连回家这件事也能被做成节目", "s")]),
        ("听过第三天的壁画以后，你下回更想补什么？", "guide",
         [("补完之前没听的壁画故事", "c"), ("重看最中意的一段", "a")]),
        ("熟悉一点以后，再回去会先选什么？", "mode guide",
         [("换简单，把故事完整看一遍", "s"), ("保持正常，重试当时卡住的平台", "t")]),
    ]),
]


def authored_slot(number, scene, purpose, rows):
    variants = []
    for index, (prompt, source_keys, choices) in enumerate(rows):
        offset = (number + index - 1) % len(choices)
        ordered = choices[offset:] + choices[:offset]
        variants.append({
            'key': 'primary' if index == 0 else f'alt-{index}',
            'text': prompt,
            'scene': scene,
            'question_type': 'situational_action' if number <= 8 else 'experience_reflection',
            'source_ids': [f'{PREFIX}_{key}' for key in source_keys.split()],
            'modes': [],
            'options': [{'id': letter, 'label': label, 'signal': SIGNALS[signal]}
                        for letter, (label, signal) in zip('ABCD', ordered)],
            'design_purpose': purpose,
            'interpretation_boundary': "题面围绕虚构雪地片场、画面线索、道具、鞋子、壁画、乌鸦和检查点。角色行为只写游戏 UI、观察和阅读。",
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    "native.ministry-of-broadcast", "围城里的演出", ["steam-874040"],
    "《围城里的演出/Ministry of Broadcast》Steam Windows 正式独立版（App 874040，2020-01-30，公开 Build 4904803），含正式简中和后续故事难度。",
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=("普通玩法与简单故事档都有称为“翻墙秀”的相同关卡与谜题。",
           "用开场、第一天和回放界面给晚期体验换题，不使用其他平台版本独有内容。",),
)]
