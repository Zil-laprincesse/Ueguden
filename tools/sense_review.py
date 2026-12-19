"""Editorial readings for U7. Numbers refer to immutable U7 identifiers."""
import re
from pathlib import Path
from collections import defaultdict


def ids(numbers):
    return set(map(int, numbers.split()))


# Explicit lexical decisions for the U7 verb inventory.
INTRANSITIVE = ids("""
16 17 69 95 101 126 134 152 155 167 173 182 195 270 272 283 299 300 325
371 450 462 471 477 482 507 542 543 572 589 615 636 663 669 670 676 721
743 744 745 761 773 788 824 830 836 839 855 860 869 873 894 926 928 938
947 949 956 957 968 971 988 1008 1056 1062 1070 1074 1077 1080 1089 1099
1110 1144 1155 1158 1159 1174 1223 1239 1245 1253 1261 1271 1292 1304
1322 1339 1361 1374 1385 1387 1389 1414 1416 1438 1468 1476 1518 1533
1536 1561 1569 1588 1589 1590 1605 1607 1613 1658 1671 1704 1708 1710
1737 1765 1813 1839 1861 1902 1910 1938 1957 1970 1994 2015 2018 2041
2065 2068 2074 2075 2083 2084 2104 2110 2112 2147 2211 2213 2231 2245
2260 2261 2298 2308 2312 2325 2339 2389 2399 2421 2464 2467 2468 2470
2476 2516 2522 2531 2566 2584 2606 2639 2664 2677 2678 2688 2724 2734
2753 2756 2762 2778 2799 2815 2828 2841 2857 2864 2876 2917 2921 2926
2990 3001 3010 3020 3037 3039 3099 3105 3106 3110 3112 3116 3130 3144
3169 3178 3179 3192 3196 3200 3210 3222 3228 3254 3256 3271 3345 3350
3363 3387 3399 3408 3450 3459 3466 3487 3488 3497 3511 3526 3531 3545
3610 3621 3625 3631 3634 3635 3636 3681 3682 3688 3704 3713 3729 3764
3836 3875 3905 3920 3925 3928 3941 3957 4013 4028 4029 4041 4054 4056
4059 4066 4068 4073 4077 4078 4081 4084 4103 4111 4115 4118 4124 4128
4132 4138 4149 4159 4165 4171 4182 4205 4209 4226 4241 4260 4263 4264
4266 4298 4308 4325 4339
""")
ALTERNATING = ids("""
3 37 39 70 114 157 213 242 253 310 392 514 530 644 892 958 994 1007
1022 1034 1040 1045 1358 1508 1650 1750 1833 1875 1931 1936 2152 2224
2328 2380 2483 2702 3145 3150 3204 3262 3410 3426 3556 3637 3638 3650
3711 3909 3922 3946 3964 4072 4156 4181
""")
TRANSFER = ids("90 558 559 617 736 739 749 766 1547 1606 1610 1823 2442 2766 3072 3385 3386 3908")
CLAUSE = ids("62 594 595 606 651 903 919 1186 1259 1575 1600 1894 1895 1926 2006 2331 2332 2334 2705 2706 2782 2847 3032 3153 3173 3174 3343 3403 3616 3722 3952 4094 4175 4258")
GOAL = ids("95 126 182 636 855 873 1590 1613 2543 3049 3144 4165")
SPLITS = {
    313: "遗憾|惋惜", 562: "当……时|何时", 923: "是（系词）|存在",
    1078: "飞翔的|飞翔者", 1096: "远的|远远地", 1154: "霜|寒冷的",
    1477: "谦虚地|谦逊的", 1931: "咨询，商议|任顾问",
    2103: "光，光明|光明的", 2407: "量|更多", 2560: "一些，若干|少量",
    3326: "原因|因为", 4156: "驾驶|行驶", 4222: "毒蛇|毒蛇的",
}

EXAMPLES = {
    (923, 1): "Sovma belat estge.",
    (923, 2): "Mlnkma sovæt estge.",
    (578, 1): "Ya poemagàlo dæs daphtutçeom.",
    (745, 1): "Tokinma dormirgegel.",
    (4199, 1): "Ya lotgàlo vidgeom.",
    (3343, 1): "Ya scigeom ve lot vençeder.",
    (4162, 2): "Lot sovon vençeder.",
    (3861, 1): "Tré tokintémé vençegal.",
    (3607, 1): "Tré belat sovtémé estgegal.",
    (2406, 1): "Ya mlnkgàlo daphgeom.",
    (84, 1): "Akvoma sovæt estge.",
}


def frame(n, index):
    if n == 923:
        return (["系词"], "主格＋表语＋系词") if index == 1 else (["一价"], "主格＋可选方位格＋存在动词")
    if n in GOAL:
        return ["一价"], "主格＋可选目标与格＋动词"
    if n in (384, 647, 3448):
        return ["主语及表语"], "主格＋表语＋动词"
    if n in (643, 2739, 2982):
        return ["情态补语"], "主格＋动作补语＋动词"
    if n in TRANSFER:
        return ["三价"], "主格＋接收者与格＋内容宾格＋动词（语境已知时可省接收者）"
    if n in CLAUSE:
        return ["二价"], "主格＋宾格＋动词，或主格＋动词＋ve 命题"
    if n in (1931, 4156):
        return (["二价"], "主格＋宾格＋动词") if index == 1 else (["一价"], "主格＋动词")
    if n in ALTERNATING:
        return ["一价", "二价"], "自主事件用主格，涉及外部对象时另加宾格"
    if n in INTRANSITIVE:
        return ["一价"], "主格＋动词"
    return ["二价"], "主格＋直接宾格＋动词"


def concordance():
    root = Path(__file__).resolve().parents[1]
    refs = defaultdict(list)
    for path in sorted((root / 'corpus').glob('*/*.md')):
        for line, raw in enumerate(path.read_text(encoding='utf8').splitlines(), 1):
            if line < 7 or raw.startswith(('#', '|', '>')):
                continue
            for token in set(re.findall(r'[^\W\d_]+', raw.casefold())):
                refs[token].append(f'{path.relative_to(root).as_posix()}:{line}')
    return refs


def review(entry, base, refs):
    n = int(entry['uid'][3:])
    word = entry['word']
    ipa = entry['ipa'].strip('/')
    pos = entry['pos'].split('/')
    if word == "ven" and pos == ["词根"]:
        pos.append("动词")
    glosses = SPLITS.get(n, entry['gloss']).split('|')
    etym = entry['etym']
    matches = refs.get(word.casefold(), [])
    entry['form_refs'] = matches[:3]
    entry['form_hits'] = len(matches)
    senses = []
    for i in range(1, max(len(pos), len(glosses)) + 1):
        role = pos[min(i, len(pos))-1]
        gloss = glosses[min(i, len(glosses))-1]
        s = dict(base, pos=role, gloss=gloss, sense_no=i,
                 sense_id=f"{entry['uid']}-S{i}", review_status="部分审定",
                 source="第七版 " + entry['uid'] + "；AI 编辑推定，例句为教学拟例")
        if role == "动词":
            if "valency" not in entry or n == 923:
                s['valency'], s['case_government'] = frame(n, i)
            s['frame_source'] = "作者明示" if "valency" in entry else "编辑推定"
            if n == 923:
                s['frame_source'] = "据作者明示拆分"
            s['collocation_restrictions'] = {
                578: "宾语为可阅读内容，语境明确时可省",
                745: "睡眠主体，无直接宾语",
                4199: "视觉对象作宾语",
                3343: "可接知识对象或 ve 命题",
                4162: "移动主体，可附目标",
                923: "表语说明身份或性质" if i == 1 else "存在物可附位置",
            }.get(n, "接收者与转移物分开标格" if n in TRANSFER else
                  "可引出命题内容" if n in CLAUSE else
                  "主语为发生变化的实体" if gloss.startswith('变成') else
                  "宾语为发生变化的实体" if gloss.startswith('使') and not gloss.startswith('使用') else "待审定")
        else:
            s['valency'] = "不适用"
            if role == "形容词":
                s.update(case_government="与中心语格一致，不标数", collocation_restrictions="定语在名词前，独用保留形容词格尾")
            elif role == "名词":
                s['case_government'] = "依句法角色取格"
            elif role == "数词":
                s.update(case_government="基数定语不变格", collocation_restrictions="直接计量可数名词时按整个数值判数")
            elif role == "副词":
                s['case_government'] = "常规体不变格"
            elif role in ("前缀", "后缀"):
                s.update(case_government="不独立取格", morphological_analysis=role, collocation_restrictions="附着语素，不能独立成词")
            elif n in (590, 635, 160, 2977):
                s['case_government'] = "前接 de，后接裸干" if n == 590 else "跟在方位格短语之后"
        s['countability'] = "不适用"
        if role == "名词":
            key = re.split('[，。；（]', gloss)[0]
            s['countability'] = "可数" if key in INDIVIDUAL else "待审定"
            for label, terms in [
                ("不可数", "水 空气 光 霜 火 雪 雨 血 泥土 沙子 黄金 铁 铜 盐 糖 牛奶 米饭 大米 酒 石油 煤 木材 玻璃 棉花 氧气 蒸汽 烟雾 爱 自由 和平 幸福 勇气 智慧 知识 健康 友谊"),
                ("集合", "人群 群众 军队 民族 团队 家庭 群体 队伍 观众"),
                ("度量单位", "公斤 千克 厘米 千米 公里 毫米 毫升 公升 秒 分钟 小时 年 月份"),
                ("可数", "人 房子 书 诗 歌 事情 事务 苹果 鸟 猫 狗 马 树 石头 椅子 桌子 学校 学生 老师 教师 朋友 男人 女人 孩子 城市 国家 河流 山 花 星星 眼睛 手 脚 头 门 窗户 毒蛇 飞翔者 原因 信件")
            ]:
                if key in terms.split():
                    s['countability'] = label
            if key in MASS:
                s['countability'] = "不可数"
            if key in GROUP:
                s['countability'] = "集合"
            if key in UNIT:
                s['countability'] = "度量单位"
            if key in VARIABLE:
                s['countability'] = "待审定"
            s['countability_source'] = "编辑推定，限首义" if s['countability'] != "待审定" else "语境或词义未定"
            if s['countability'] == "可数":
                s['collocation_restrictions'] = "基数恰为一用单数，其余用完整复数"
            elif s['countability'] == "不可数":
                s['collocation_restrictions'] = "物质或抽象义用单数，计量时由单位标数"
            elif s['countability'] in ("集合", "度量单位"):
                s['collocation_restrictions'] = "直接计量单位或集合本身，成员的数另判"
        if 'ˈ' in ipa:
            s['stress_position'] = "原 IPA 主重音自 " + ipa.split('ˈ',1)[1].split('.')[0] + " 起"
        if '.' in ipa and not 1605 <= n <= 1614:
            s['syllabification'] = ipa
        if 1605 <= n <= 1614:
            s.update(stress_position="待审定", review_status="有争议")
        if re.search('未知|不详|待查|不明|待考', etym):
            s['etym_evidence_grade'] = 'U'
        elif re.search('推测|可能|疑似', etym):
            s['etym_evidence_grade'] = 'D'
        elif '+' in etym or '＋' in etym:
            s.update(etym_evidence_grade='C', morphological_analysis=etym)
        else:
            s['etym_evidence_grade'] = 'U'
        for reg in ('口语','正式','诗歌体','古体','书面语'):
            if reg in gloss:
                s['register'] = reg
        if (n,i) in EXAMPLES:
            s['example'] = EXAMPLES[n,i]
        senses.append(s)
    entry['senses'] = senses


INDIVIDUAL = set("""
渡口 勇士 杏 徽章 对手 广告 律师 祭坛 堤坝 竞技会 醋栗 协议 谜 腰带 学院 标枪 账户 事故 战斧 演员 水渠 爱人 大使 美国人 芒果 磨盘 誓约 锚 动物 灵魂 白桦 扉页 蚁 船舱 洞穴 公告 项链 锯子 附录 药房 罗汉 竞技场 松树 拱门 武器 衣柜 机场 建筑师 神殿 盟友 禅房 盘子 葡萄藤 天文学家 星辰 凿子 智者 运动员 原子 皮靴 耳朵 瞭望台 汽车 吊灯 犀牛 杏仁 面包房 铜匠 细菌 水囊 渔民 阳台 强盗 粽子 楼房 银行 酒吧 蜂箱 气压计 圣殿 棍 鼠 电池 蜂 熊 钱币 松鼠 长椅 山崖 野兽 木瓜 图书馆 屏风 传记 生物 桦树 长老 自行车 饼干 节日 先知 薄饼 山顶 黄牛 野猪 小船 菩提树 螺栓 炸弹 旗帜 木桶 植物学家 蜡烛 面包师 酒瓶 宾客 手臂 树枝 砧板 钱包 兄弟 铃铛 刷子 庙宇 鳄鱼 子弹 灯泡 柚子 蝴蝶 书桌 公共汽车 帐篷 清真寺 帽子 皇后 钢笔 首领 马 核桃 鸡 姐妹 女士 舞蹈家 金币 纪念碑 议员 鹿 手指 猎人 词典 文件 手稿 床单 女巫 鸭 船 鹰 编辑 婚礼 工匠 地图 教堂 妻子 丈夫 青蛙 作家 企业 大陆 书信 斧头 驴 围巾 井 池塘 碗 词语 工厂 药店 农民 灯塔 窗 笼子 别针 歌曲 女儿 电影 儿子 鱼 岛屿 叶子 喷泉 叉 市场 相机 照片 叉子 句子 石碑 匕首 贝壳 戒指 大象 火车站 客人 蛋糕 旅人 礼物 冰山 山羊 狮子 医生 笔 房屋 齿轮 记者 法官 朋友 沙发 汽车 键盘 教室 顾客 男孩 骑士 教练 公司 计算机 合同 医院 王后 商人 湖泊 书店 床 字母 地方 机器 电脑 话筒 镜子 手机 会议 修道院 博物馆 报纸 眼睛 火山 军官 眼镜蛇 城镇 雕像 画家 母亲 父亲 脚 诗人 门 桥 旗帜 公主 王子 囚犯 教授 女孩 问题 答案 餐馆 床 机器人 故事 卫星 蛇 毛巾 卧室 司机 厨师 雨伞 鞋子 音节 狗 士兵 蜘蛛 灯 车站 星星 桌子 电话 杯子 玩具 人 女人 火车 桌 大学 科学家 手表 网站 房间 兔子
""".split())
UNIT = set("克 公顷 星期 秒钟 周 千年 世纪 日 时辰 卡路里".split())
GROUP = set("部落 群岛 树林 竹林 橡树林 教会 骑兵 菌类 密林 方阵 联盟 森林 蜂群 大批武装部队 政府 人类 禁卫军 父母 内阁 商队 舰队 班级 委员会 协会 合唱团 军团 立法机关 畜群 成群的官员 乐队 议会 政党 人民 丛林 狼群 元老院 社团 常备军 繁星 鸟群".split())
VARIABLE = set("""林间 梵天 梵 佛陀 白天 中心 天空 太阳 法 一半 指挥 此岸 低处 荒野 大地 远方 天边 高处 薄伽梵歌 家 今天 此夜 浅处 人间 克里姆林 昆达里尼 阈界 摩诃婆罗多 其间 部 月 世界 明天 北方 现在 奥林匹克 世界各地 过去 极 往世书 点 根 罗摩衍那 其余的 俄罗斯 空 湿婆 景 中午 旧世界 彼岸 玉桂狗 星期一 星期二 星期三 星期四 星期五 星期六 星期日 九月 十月 昨天 午夜 乌克兰 奥义书 吠陀 毗湿奴 外部 路边 深处 组 滴 次 块 份 堆 倍 杯 侧 中途 夏日 秋日 春日 冬日""".split())
MASS = set("""
管理 生姜 沉香 大蒜 美学 烤肉 以太 平等 平衡 公正 代数 公海 意义 爱情 皮毛 必然 无我 消灭 无常 掌声 烽火 贵族制 算术 艺术 医术 资产 香醋 醋 天文 保险 关注 氛围 黎明 竹 甜菜汤 罗勒 蜡染 虾酱 美丽 热 珠宝 积雪 薄雾 米酒 拳击 培根 仁慈 红菜汤 植物学 精彩 鱼露 染料 米线 商业 檀香 蝉声 灰烬 感谢 泉水 数据 民主 树皮 抑郁 冥想 辩证 尊严 勤勉 强弱 动力 炸药 外交 多样 赞美 欺诈 雷 睡眠 树脂 怀疑 疑惑 食物 丝绸 经济 兴奋 小豆蔻 情感 能量 毛毡 娱乐 嫉妒 认识论 干旱 伦理 傍晚 进化 饥饿 陶器 发烧 击剑 布施 忠诚 信心 信任 骄傲 哲学 金融 稳固 物理 热汤 米粉 勇敢 力量 运气 混沌 财宝 雷电 霜冻 粮食 毛皮 未来 腌姜 天然气 汽油 地理 地质 体操 冰 蜂蜜 菩提 黄昏 光荣 喜悦 蜂蜡 语法 宽宏大量 谷物 脂肪 荞麦 治理 咖喱 毛发 硬件 姜黄 和谐 头发 脱发 皮肤 爱欲 草 跳高 历史 肉汤 人性 诚实 荣耀 羞耻 骑马 棉布 谦虚 粥 大麦 围棋 鱼子酱 想象 尘土 印刷 靛蓝 信息 互联网 直觉 瑜伽 酸奶 冰雪 菠菜 曙光 正义 冰淇淋 礼貌 几何 行李 柔道 歌舞伎 花道 可可 钙 甘蔗 混乱 任性 空手道 慈爱 业力 慈悲 燕麦粥 现金 苦 化学 剑道 芹菜 黄油 黑麦面包 孜然 香菜籽 弓道 闲话 苔藓 面包 麻布 正午 煤炭 长跑 愤怒 精致 果酱 困惑 混凝土 一致 意识 内容 熏鱼 宇宙 信用 成长 粉笔 书写 信纸 静止 文化 好奇心 格瓦斯 勤劳 劳动 土地占有 千层面 激光 薰衣草 炭火 负债 木头 抒情 深刻情感 文学 贪婪 逻辑 残羹 跳远 纸 野草 水稻 傲慢 通心粉 大理石 抹茶 数学 物质 材料 蜜酒 医学 蜂蜜酒 月光 形而上学 金属 气象 家具 矿物质 怜悯 味噌 雾气 愚痴 解脱 君主制 死 死亡 芥末 音乐 奶汁 椰子饭 炒饭 自然 航海 雾 糯米 虚无主义 涅槃 泥沙 能剧 海苔 思念 心智 服从 绿茶 露水 永恒 果酒 亚麻 啤酒 油 寡头制 橄榄油 小麦 本体论 舆论 秩序 烛光 玻璃 燕麦 冻土 红椒粉 香水 耐心 意面 罪恶 精神 完美 香菜 虔诚 塑料 烟尘 诗学 胡椒 政治 灰尘 重量 瓷 生命力 急救 预防 进步 火腿 小米 蛋白质 审慎 心理 质量 数量 咖啡 拉面 薄荷 救赎 修辞 流体 皮革 黑麦 橡胶 冰雹 俄语 柠檬草 沙 茶道 藏红花 清酒 酱汁 禅定 辣酱 热血 肥皂 安全 水泥 煎茶 确信 奴役 洗发水 寂静 烧酒 书道 将棋 酱油 菜汤 巧克力 稻谷 学问 对称 简单性 真诚 酸奶油 荞麦面 软件 孤独 面糊 甜 汤 意大利面 空间 体育 安稳 静力 钢铁 暮色 汗 痛苦 相扑 芝麻 寿司 福祉 光泽 烟草 竹子 税收 苦行 技术 气质 节制 天气 速度 神学 荣誉 恐惧 独裁 豆腐 旅游 贸易 奶酪 肉桂 乳酪 乌冬面 香料 鱼汤 独特性 团结 急切 花粉 仇恨 慷慨 悲伤 墨汁 香气 真空 不安 风 举重 宽恕 麦 肉 活力 葡萄酒 美德 生命 人生 伏特加 羊毛 麦酒 晨光 摔跤 旅行 麦子 玉米 姜 锌 动物学 酸汤
""".split())
