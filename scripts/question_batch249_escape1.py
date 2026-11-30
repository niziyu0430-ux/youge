"""Escape Simulator (2021), base-game rooms in native desktop solo play."""
from question_authoring import pack, question, source


STORE = 'ESC1249_STORE'
EGYPT = 'ESC1249_EGYPT'
SPACE = 'ESC1249_SPACE'
HOUSE = 'ESC1249_HOUSE'
VIDEO = 'ESC1249_VIDEO'
WALKTHROUGH = 'https://steamcommunity.com/sharedfiles/filedetails/?id=2628078736'

SOURCES = [
    source(STORE, 'Pine Studio：密室逃脱模拟器官方商店页',
           'https://store.steampowered.com/app/1435790/?l=schinese', 'official_store',
           '本体关卡可以单独游玩|可以拿起和检查物品、固定线索、移动摆设和打碎罐子'),
    source(EGYPT, '第一手实玩记录：埃及迷宫', WALKTHROUGH,
           'firsthand_gameplay_documentation',
           '第一间密室：行李箱、除沙刷、数字书、四块金字塔顶和最后三扇门|亡者之室：圣甲虫石棺、红石称重、机关罐与胡狼像|黄金密室：刻字红箱、圆盘、罐子、拉杆、藏物和彩蛋|危险之室：杠杆和动物按钮、镐与代币、外圈迷宫|塔顶：石板对应建筑、柱子对应星座'),
    source(SPACE, '第一手实玩记录：太空漂流', WALKTHROUGH,
           'firsthand_gameplay_documentation',
           '紧急苏醒：失重、地板电盘、浮杯、机器人和三节电池|走廊事故：地板接线、复制仪、无人机和残卡|实验室：彩球分子模型、游戏内喷灯、机器人和两个合成终端|减压舱：游戏内保险丝与舱压、宇航服配件|太空行走：游戏内起重机、维修电池、地板管路与代币'),
    source(HOUSE, '第一手实玩记录：埃奇伍德庄园', WALKTHROUGH,
           'firsthand_gameplay_documentation',
           '脑力检查：摆钟、报纸、书锁、可移画框|图书馆：蝴蝶画、唱片机和藏在家具里的代币|阁楼：兔子锁盒、打字机、亮灯窗户、投影仪与玩具|迷失的灵魂：转筒画片、行星装置、通灵板和通关后仍可停留|地下实验室：足印、蝴蝶钟、植物和楼顶'),
    source(VIDEO, '第一手实玩录像：本体关卡与代币',
           'https://www.youtube.com/watch?v=moMKFQa0hfo', 'firsthand_gameplay_video',
           '04:25 起是埃及迷宫|43 分钟左右切换至太空漂流|太空行走代币片段从 1:10:49 开始'),
]
for record in SOURCES:
    record['checked_at'] = '2026-11-30'


def authored_slot(number, scene, purpose, primary, second, third):
    text, choices, signals, reference = primary
    other_text, other_choices, other_signals, other_reference = second
    last_text, last_choices, last_signals, last_reference = third
    row = question(number, scene, text, choices, signals, purpose, reference,
                   (other_text, other_choices, other_signals))
    row['variants'][1]['source_ids'] = [other_reference, STORE]
    replacement = question(number, scene, last_text, last_choices, last_signals,
                           purpose, last_reference, (other_text, other_choices, other_signals))
    last = replacement['variants'][0]
    last.update(key='ALT2', scene=scene + '的第三个场景')
    row['variants'][0]['source_ids'].append(STORE)
    last['source_ids'].append(STORE)
    row['variants'].append(last)
    return row


QUESTIONS = [
    authored_slot(1, '开场先碰哪一件', '看开场优先推进机关、查线索还是顺手找藏品。',
        ('刚进埃及第一间密室。行李箱里有刷子和红书，石盒上还盖着沙。你先做什么？',
         '拿刷子清石盒，先看看底下是什么|翻红书，先弄懂这些数字怎么读|挪开盆罐，找边角里的代币', 'try_available_setup p c', EGYPT),
        ('太空舱里还没恢复重力。扳手在玻璃后，杯子还在飘，平板也能读。你先管哪样？',
         '拿扳手，掀开地板电盘|先收起杯子，免得一开重力就摔碎|翻平板，先看恢复重力的说明', 'stated_objective_progress optional_objective game_reference_first', SPACE),
        ('刚进庄园阁楼。打字机、亮着几扇窗的玩具屋和地球仪都能看。你先动哪件？',
         '去数亮灯的窗户，试试抽屉锁|摆弄地球仪，看看能按哪些地点|在打字机上打一行字', 'p try_available_setup i', HOUSE)),
    authored_slot(2, '线索怎样用', '找线索卡住时，比较对照推理、动手试和改走另一条线。',
        ('黄金密室的红箱上有刻字，旁边的圆盘能转，地上还摆着罐子。你先从哪边下手？',
         '固定红箱上的刻字，对着它转盘|先转一圈圆盘，摸清每格怎么变|敲一个罐子，看里头藏了什么', 'p try_available_setup w', EGYPT),
        ('走廊的读卡器能读出两张残卡的部分数字。你会怎么拼出门禁码？',
         '每读一张就记下它还亮着的数字|先找两张卡都能读出的那几格，再补缺的', 'puzzle_process_recording p', SPACE),
        ('庄园书桌的锁要看深红色书页上的书形记号。架上还有书没翻。你从哪里查起？',
         '先翻打开的书，定下记号该怎么数|先找齐深红色的书，再一口气对照|先放下书锁，去看画框背后', 'p puzzle_action_plan w', HOUSE)),
    authored_slot(3, '主线、代币和彩蛋', '在推进与可选探索之间作选择。',
        ('金字塔顶的石板还没排好，头顶已经能看到星座。你先做什么？',
         '对着远处建筑排石板|抬头找星座，先认柱子上的图案|沿边走一圈，找漏掉的代币', 'stated_objective_progress p c', EGYPT),
        ('紧急苏醒里，门边已经打开电池槽。玩具机器人还在，你手里也有一节好电池。你想先做哪件？',
         '把电池安到门边，继续凑齐三节|给机器人装上电池，听听它会说什么', 'stated_objective_progress w', SPACE),
        ('图书馆的唱片机就在眼前，蝴蝶挂画也还没拼。你留一点时间给哪边？',
         '找齐蝴蝶画，按翅膀拼起来|低头看唱片机喇叭里，找藏的代币', 'p c', HOUSE)),
    authored_slot(4, '先排步骤还是马上试', '观察动手试、排流程和先看机关提示的习惯。',
        ('亡者之室里，你拿到撬棍，旁边有竖着的石棺和木箱。你先撬什么？',
         '撬开石棺，把里面的符号记下来|先撬木箱，看看能不能补到代币', 'puzzle_process_recording c', EGYPT),
        ('走廊的金属复制仪没电，地板下能看到电缆。你要接线，会怎么开头？',
         '先掀地板，找齐盒里和地板下的接头|先看电缆通到哪，排好走线再动手|先断电，从电箱一端接着试', 'objective_requirement_review puzzle_action_plan available_operation_trial', SPACE),
        ('阁楼的投影仪还缺零件。你看见镜子、兔子锁盒和玩具屋。你先走哪条线？',
         '看镜背后，找打字机旁抽屉的钥匙|数玩具屋的亮窗，试开左抽屉|翻兔子锁盒，看看打字机能帮上什么', 'scene_inspection p puzzle_action_plan', HOUSE)),
    authored_slot(5, '有两个机关都能推进', '同一段时间两个入口都合理时，观察主动选择。',
        ('黄金密室里，三个小金字塔能看到里面的球，刻字箱里也摆着彩石。你先解哪边？',
         '按金字塔的大小数球，去试数字锁|数刻字箱内各色宝石，去转鹰头圆盘', 'p puzzle_process_recording', EGYPT),
        ('太空实验室里，合成器能用，制造机旁也有一罐氦。你先在哪台机器上忙？',
         '先用氦做冷却剂，把现成的一步做完|先找柜里的材料，去合成器凑齐下一件', 'stated_objective_progress objective_requirement_review', SPACE),
        ('地下实验室里，墙上有动物足印，蝴蝶也飞过花盆边。你先追哪道谜题？',
         '沿地面和墙壁数足印|盯一会儿蝴蝶，拿颜色和花盆图案对照钟面|先看看植物底下，找我还缺的代币', 'objective_requirement_review p c', HOUSE)),
    authored_slot(6, '卡住时换个什么办法', '区别游戏内核对、试机关和寻找另一条可行线索。',
        ('埃及第一间密室里，刷掉沙后露出了石盒上的数字。你认得一些符号，输入还是错。下一步呢？',
         '回去翻红书，逐个核对符号的值|把红书固定在屏幕上，边对照边算|先不输密码，去摆弄旁边的狮身人面像', 'game_reference_first p try_available_setup', EGYPT),
        ('太空实验室里，分子模型的彩球数乱成一团，数字锁还没开。你打算怎么理？',
         '三个模型排在一起，先只数一种颜色|重读平板，弄清数字锁要你找什么|先记下每个模型的三种颜色各有几颗', 'p game_reference_first puzzle_process_recording', SPACE),
        ('迷失的灵魂里，转筒里看得到画片，但你还分不清数字。你怎么接着试？',
         '一张一张换画片，盯准筒缝看|先把认得出的数字记下来，再换下一张|把转筒留着，先摆另一边的行星', 'try_action_variant puzzle_process_recording seek_other_route', HOUSE)),
    authored_slot(7, '要不要在机关上多待一会', '看玩法的取舍，结算表现不用于判断能力。',
        ('危险之室的骆驼、蝎子和太阳都能挪。拨杆才试了一次，墙边还有一把镐。你接下来做什么？',
         '先把题上的每一段移动顺序排清楚|逐个按键，看看拨杆控制的是哪边|先试试镐能敲开的那块墙脚', 'puzzle_action_plan try_available_setup w', EGYPT),
        ('金属复制仪已经做出一个能装的零件，另一件也要做。你接下来会怎么用这台机器？',
         '趁刚弄懂，再试用更少循环做出零件|照顺手的步骤出件，先把无人机装起来', 't stated_objective_progress', SPACE),
        ('庄园阁楼的打字机已经夹好纸，抽屉里的兔子锁盒就在边上。你想先打什么？',
         '照兔子锁盒上的数字打出线索|随便打一整页，看游戏会不会给成就', 'p optional_objective', HOUSE)),
    authored_slot(8, '快到门口时怎么选', '把完成关卡与自主探索写成不同的真实行动。',
        ('埃及第一间密室的出口钥匙刚拿到。你还没搜遍柱子后面。你会现在开门吗？',
         '拿钥匙去试那几扇门|拿刷子回柱子边，看看沙里还有什么', 'stated_objective_progress c', EGYPT),
        ('太空行走已经能拉下舱门开关。你还没通过舱门终端打开另一块看中的地板。接下来呢？',
         '拉开关，先过这一关|回终端试那块地板，找额外的代币', 'stated_objective_progress c', SPACE),
        ('通灵板解开了，庄园的通关界面出来了。你注意到桌子还能变化。你会怎么选？',
         '留在房间，看看桌脚下面|先结束本关，换一间还没玩的密室', 'w seek_other_route', HOUSE)),
    authored_slot(9, '第一次解出来最记得什么', '回忆确实可见的机关回馈、推理或细节。',
        ('第一次解开亡者之室时，哪一段你到现在还记得？',
         '用秤算出红石符号对应的数|撬开石棺，终于看到藏在里面的符号|把罐盖配齐，看到胡狼像机关收尾', 'p w feedback_engine', EGYPT),
        ('第一次从走廊事故脱身，哪一步对你最有意思？',
         '顺着电缆理清复制仪该怎么通电|给无人机装好零件，再转过去开路|把两张残卡拼成一套完整读数', 'puzzle_action_plan feedback_engine p', SPACE),
        ('你想起图书馆那一关，会先想起什么？',
         '蝴蝶画终于拼到翅膀对上时|唱片拼起来放上唱片机，听见声音时|换个角度，突然在壁炉里找到代币时', 'p feedback_engine c', HOUSE)),
    authored_slot(10, '重玩想练什么', '重回已玩房间时的目标是练熟、补收集、看反馈或复看。',
        ('黄金密室通关后你又进了一次。你打算拿这次做什么？',
         '把转盘到开红箱的顺序走熟一点|翻一下原来没仔细看的收音机和罐子|快速摔罐子，试着做那个成就', 't c optional_objective', EGYPT),
        ('如果再开一次紧急苏醒，你更想重跑哪一段？',
         '重练从破玻璃拿扳手到恢复重力这段|试着把浮着的杯子全留到通关|重新翻找机器人和狗的投影，慢慢看细节', 't optional_objective w', SPACE),
        ('你重开脑力检查那间屋。这次最想补做哪一步？',
         '从沙发报纸重新推一遍摆钟谜题|移开画框，补拿保险箱里的代币|沿着桌上的线索把出门的路线再走一遍', 'p c t', HOUSE)),
    authored_slot(11, '记得最清楚的线索形状', '比较记住环境提示、动手机关和隐藏细节的原因。',
        ('危险之室里有动物按钮、镐和最后的外圈迷宫。对你来说，最有那关味道的是哪一段？',
         '拨杆一换，动物走的方向就变了|从墙脚敲出一枚代币|转着外圈把迷宫一点点对通', 'feedback_engine c p', EGYPT),
        ('减压舱那间你更喜欢哪种推进感？',
         '对着舱里的规定找出对应的锁码|把散在各处的配件一件件装上宇航服|翻开维修面板，沿着提示去找匹配的游戏内零件', 'p objective_requirement_review device_status_review', SPACE),
        ('回想庄园阁楼，你最喜欢它把线索藏在哪儿？',
         '数玩具屋亮窗也能拿到胶卷|把胶卷、镜头、灯泡装回投影仪|沿着全家福线索重新理解房里的玩具', 'p feedback_engine story_keeper', HOUSE)),
    authored_slot(12, '过关后还想记下什么', '从已经完成的关卡回顾玩家愿意保留的线索。',
        ('埃及第一间密室打完了。如果只记一样，下次进来你会记什么？',
         '那本红书和石盒上的数字怎么对|四块金字塔顶是在哪里找到的|刷柱子找代币时差点漏看哪儿', 'p puzzle_process_recording c', EGYPT),
        ('太空行走打完了。你想把哪一段留给下次自己再试？',
         '起重机吊起发红光的电池那段|记好地板管路路线，下回试另一条|绕着外舱查一圈，补找还缺的代币', 'feedback_engine try_action_variant c', SPACE),
        ('迷失的灵魂玩完了。下次想在这间多花一点时间，你会回头看什么？',
         '弄清转筒画片上的数字分别怎么显出来|慢慢看摆好行星后，装置哪里有变化|等通关后桌子浮起来，把漏的代币捡了', 'p feedback_engine c', HOUSE)),
]

PACKS = [pack('esc1249', '密室逃脱模拟器', ['steam-1435790'],
              'PC 本体的单人密室', QUESTIONS,
              ['涵盖埃及迷宫、太空漂流、埃奇伍德庄园，各槽可跨房间换题。',
               '题面使用游戏内道具和相互独立的真实行动；英文房间名以资料原文识别。'])]
