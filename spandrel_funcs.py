"""مولّد تلقائياً — مكتبة spandrel لـ APL.

مكتبة spandrel للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية spandrel، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SPANDREL_FUNCS = {
    "سباندريل_ارتشيتيكتوريس_ATD_ATD_ارتش": "spandrel.architectures.ATD.ATDArch",
    "سباندريل_ارتشيتيكتوريس_ATD_ATD_ارتش_حمّل": "spandrel.architectures.ATD.ATDArch.load",
    "سباندريل_ارتشيتيكتوريس_CRAFT_CRAFT_ارتش": "spandrel.architectures.CRAFT.CRAFTArch",
    "سباندريل_ارتشيتيكتوريس_CRAFT_CRAFT_ارتش_حمّل": "spandrel.architectures.CRAFT.CRAFTArch.load",
    "سباندريل_ارتشيتيكتوريس_DAT_DAT_ارتش": "spandrel.architectures.DAT.DATArch",
    "سباندريل_ارتشيتيكتوريس_DAT_DAT_ارتش_حمّل": "spandrel.architectures.DAT.DATArch.load",
    "سباندريل_ارتشيتيكتوريس_DITN_DITN_ارتش": "spandrel.architectures.DITN.DITNArch",
    "سباندريل_ارتشيتيكتوريس_DITN_DITN_ارتش_حمّل": "spandrel.architectures.DITN.DITNArch.load",
    "سباندريل_ارتشيتيكتوريس_DRCT_DRCT_ارتش": "spandrel.architectures.DRCT.DRCTArch",
    "سباندريل_ارتشيتيكتوريس_DRCT_DRCT_ارتش_حمّل": "spandrel.architectures.DRCT.DRCTArch.load",
    "سباندريل_ارتشيتيكتوريس_DRU_نيت_DRU_نيت_ارتش": "spandrel.architectures.DRUNet.DRUNetArch",
    "سباندريل_ارتشيتيكتوريس_DRU_نيت_DRU_نيت_ارتش_حمّل": "spandrel.architectures.DRUNet.DRUNetArch.load",
    "سباندريل_ارتشيتيكتوريس_FBCNN_FBCNN_ارتش": "spandrel.architectures.FBCNN.FBCNNArch",
    "سباندريل_ارتشيتيكتوريس_FBCNN_FBCNN_ارتش_حمّل": "spandrel.architectures.FBCNN.FBCNNArch.load",
    "سباندريل_ارتشيتيكتوريس_FDAT_FDAT_ارتش": "spandrel.architectures.FDAT.FDATArch",
    "سباندريل_ارتشيتيكتوريس_FDAT_FDAT_ارتش_حمّل": "spandrel.architectures.FDAT.FDATArch.load",
    "سباندريل_ارتشيتيكتوريس_FF_تفورمير_FF_تفورمير_ارتش": "spandrel.architectures.FFTformer.FFTformerArch",
    "سباندريل_ارتشيتيكتوريس_FF_تفورمير_FF_تفورمير_ارتش_حمّل": "spandrel.architectures.FFTformer.FFTformerArch.load",
    "سباندريل_ارتشيتيكتوريس_GRL_GRL_ارتش": "spandrel.architectures.GRL.GRLArch",
    "سباندريل_ارتشيتيكتوريس_GRL_GRL_ارتش_حمّل": "spandrel.architectures.GRL.GRLArch.load",
    "سباندريل_ارتشيتيكتوريس_HAT_HAT_ارتش": "spandrel.architectures.HAT.HATArch",
    "سباندريل_ارتشيتيكتوريس_HAT_HAT_ارتش_حمّل": "spandrel.architectures.HAT.HATArch.load",
    "سباندريل_ارتشيتيكتوريس_IPT_IPT_ارتش": "spandrel.architectures.IPT.IPTArch",
    "سباندريل_ارتشيتيكتوريس_IPT_IPT_ارتش_حمّل": "spandrel.architectures.IPT.IPTArch.load",
    "سباندريل_ارتشيتيكتوريس_KB_نيت_KB_نيت_ارتش": "spandrel.architectures.KBNet.KBNetArch",
    "سباندريل_ارتشيتيكتوريس_KB_نيت_KB_نيت_ارتش_حمّل": "spandrel.architectures.KBNet.KBNetArch.load",
    "سباندريل_ارتشيتيكتوريس_MM_ريل_SR_MM_ريل_SR_ارتش": "spandrel.architectures.MMRealSR.MMRealSRArch",
    "سباندريل_ارتشيتيكتوريس_MM_ريل_SR_MM_ريل_SR_ارتش_حمّل": "spandrel.architectures.MMRealSR.MMRealSRArch.load",
    "سباندريل_ارتشيتيكتوريس_NAF_نيت_NAF_نيت_ارتش": "spandrel.architectures.NAFNet.NAFNetArch",
    "سباندريل_ارتشيتيكتوريس_NAF_نيت_NAF_نيت_ارتش_حمّل": "spandrel.architectures.NAFNet.NAFNetArch.load",
    "سباندريل_ارتشيتيكتوريس_PLKSR_PLKSR_ارتش": "spandrel.architectures.PLKSR.PLKSRArch",
    "سباندريل_ارتشيتيكتوريس_PLKSR_PLKSR_ارتش_حمّل": "spandrel.architectures.PLKSR.PLKSRArch.load",
    "سباندريل_ارتشيتيكتوريس_RCAN_RCAN_ارتش": "spandrel.architectures.RCAN.RCANArch",
    "سباندريل_ارتشيتيكتوريس_RCAN_RCAN_ارتش_حمّل": "spandrel.architectures.RCAN.RCANArch.load",
    "سباندريل_ارتشيتيكتوريس_RGT_RGT_ارتش": "spandrel.architectures.RGT.RGTArch",
    "سباندريل_ارتشيتيكتوريس_RGT_RGT_ارتش_حمّل": "spandrel.architectures.RGT.RGTArch.load",
    "سباندريل_ارتشيتيكتوريس_SAFMN_SAFMN_ارتش": "spandrel.architectures.SAFMN.SAFMNArch",
    "سباندريل_ارتشيتيكتوريس_SAFMN_SAFMN_ارتش_حمّل": "spandrel.architectures.SAFMN.SAFMNArch.load",
    "سباندريل_ارتشيتيكتوريس_SCU_نيت_SCU_نيت_ارتش": "spandrel.architectures.SCUNet.SCUNetArch",
    "سباندريل_ارتشيتيكتوريس_SCU_نيت_SCU_نيت_ارتش_حمّل": "spandrel.architectures.SCUNet.SCUNetArch.load",
    "سباندريل_ارتشيتيكتوريس_SPAN_SPAN_ارتش": "spandrel.architectures.SPAN.SPANArch",
    "سباندريل_ارتشيتيكتوريس_SPAN_SPAN_ارتش_حمّل": "spandrel.architectures.SPAN.SPANArch.load",
    "سباندريل_ارتشيتيكتوريس_اورا_SR_اورا_SR_ارتش": "spandrel.architectures.AuraSR.AuraSRArch",
    "سباندريل_ارتشيتيكتوريس_اورا_SR_اورا_SR_ارتش_حمّل": "spandrel.architectures.AuraSR.AuraSRArch.load",
    "سباندريل_ارتشيتيكتوريس_جفبجان_جفبجان_ارتش": "spandrel.architectures.GFPGAN.GFPGANArch",
    "سباندريل_ارتشيتيكتوريس_جفبجان_جفبجان_ارتش_حمّل": "spandrel.architectures.GFPGAN.GFPGANArch.load",
    "سباندريل_ارتشيتيكتوريس_دكتلسا_دكتلسا_ارتش": "spandrel.architectures.DCTLSA.DCTLSAArch",
    "سباندريل_ارتشيتيكتوريس_دكتلسا_دكتلسا_ارتش_حمّل": "spandrel.architectures.DCTLSA.DCTLSAArch.load",
    "سباندريل_ارتشيتيكتوريس_دن_CNN_دن_CNN_ارتش": "spandrel.architectures.DnCNN.DnCNNArch",
    "سباندريل_ارتشيتيكتوريس_دن_CNN_دن_CNN_ارتش_حمّل": "spandrel.architectures.DnCNN.DnCNNArch.load",
    "سباندريل_ارتشيتيكتوريس_ريتينيكس_فورمير_ريتينيكس_فورمير_ارتش": "spandrel.architectures.RetinexFormer.RetinexFormerArch",
    "سباندريل_ارتشيتيكتوريس_ريتينيكس_فورمير_ريتينيكس_فورمير_ارتش_حمّل": "spandrel.architectures.RetinexFormer.RetinexFormerArch.load",
    "سباندريل_ارتشيتيكتوريس_ريستور_فورمير_ريستور_فورمير_ارتش": "spandrel.architectures.RestoreFormer.RestoreFormerArch",
    "سباندريل_ارتشيتيكتوريس_ريستور_فورمير_ريستور_فورمير_ارتش_حمّل": "spandrel.architectures.RestoreFormer.RestoreFormerArch.load",
    "سباندريل_ارتشيتيكتوريس_ريل_CUGAN_ريل_CUGAN_ارتش": "spandrel.architectures.RealCUGAN.RealCUGANArch",
    "سباندريل_ارتشيتيكتوريس_ريل_CUGAN_ريل_CUGAN_ارتش_حمّل": "spandrel.architectures.RealCUGAN.RealCUGANArch.load",
    "سباندريل_ارتشيتيكتوريس_سافمنبسي_سافمنبسي_ارتش": "spandrel.architectures.SAFMNBCIE.SAFMNBCIEArch",
    "سباندريل_ارتشيتيكتوريس_سافمنبسي_سافمنبسي_ارتش_حمّل": "spandrel.architectures.SAFMNBCIE.SAFMNBCIEArch.load",
    "سباندريل_ارتشيتيكتوريس_سويفت_SRGAN_سويفت_SRGAN_ارتش": "spandrel.architectures.SwiftSRGAN.SwiftSRGANArch",
    "سباندريل_ارتشيتيكتوريس_سويفت_SRGAN_سويفت_SRGAN_ارتش_حمّل": "spandrel.architectures.SwiftSRGAN.SwiftSRGANArch.load",
    "سباندريل_ارتشيتيكتوريس_سوين_2_SR_سوين_2_SR_ارتش": "spandrel.architectures.Swin2SR.Swin2SRArch",
    "سباندريل_ارتشيتيكتوريس_سوين_2_SR_سوين_2_SR_ارتش_حمّل": "spandrel.architectures.Swin2SR.Swin2SRArch.load",
    "سباندريل_ارتشيتيكتوريس_سوين_IR_سوين_IR_ارتش": "spandrel.architectures.SwinIR.SwinIRArch",
    "سباندريل_ارتشيتيكتوريس_سوين_IR_سوين_IR_ارتش_حمّل": "spandrel.architectures.SwinIR.SwinIRArch.load",
    "سباندريل_ارتشيتيكتوريس_سيمو_ري_سيمو_ري_ارتش": "spandrel.architectures.SeemoRe.SeemoReArch",
    "سباندريل_ارتشيتيكتوريس_سيمو_ري_سيمو_ري_ارتش_حمّل": "spandrel.architectures.SeemoRe.SeemoReArch.load",
    "سباندريل_ارتشيتيكتوريس_كومباكت_كومباكت_ارتش": "spandrel.architectures.Compact.CompactArch",
    "سباندريل_ارتشيتيكتوريس_كومباكت_كومباكت_ارتش_حمّل": "spandrel.architectures.Compact.CompactArch.load",
    "سباندريل_ارتشيتيكتوريس_لا_ما_لا_ما_ارتش": "spandrel.architectures.LaMa.LaMaArch",
    "سباندريل_ارتشيتيكتوريس_لا_ما_لا_ما_ارتش_حمّل": "spandrel.architectures.LaMa.LaMaArch.load",
    "سباندريل_ارتشيتيكتوريس_مو_ESR_مو_ESR_ارتش": "spandrel.architectures.MoESR.MoESRArch",
    "سباندريل_ارتشيتيكتوريس_مو_ESR_مو_ESR_ارتش_حمّل": "spandrel.architectures.MoESR.MoESRArch.load",
    "سباندريل_ارتشيتيكتوريس_مو_SR_مو_SR_ارتش": "spandrel.architectures.MoSR.MoSRArch",
    "سباندريل_ارتشيتيكتوريس_مو_SR_مو_SR_ارتش_حمّل": "spandrel.architectures.MoSR.MoSRArch.load",
    "سباندريل_ارتشيتيكتوريس_ميكس_ديهاز_نيت_ميكس_ديهاز_نيت_ارتش": "spandrel.architectures.MixDehazeNet.MixDehazeNetArch",
    "سباندريل_ارتشيتيكتوريس_ميكس_ديهاز_نيت_ميكس_ديهاز_نيت_ارتش_حمّل": "spandrel.architectures.MixDehazeNet.MixDehazeNetArch.load",
    "سباندريل_ارتشيتيكتوريس_هفيسيد_نيت_هفيسيد_نيت_ارتش": "spandrel.architectures.HVICIDNet.HVICIDNetArch",
    "سباندريل_ارتشيتيكتوريس_هفيسيد_نيت_هفيسيد_نيت_ارتش_حمّل": "spandrel.architectures.HVICIDNet.HVICIDNetArch.load",
    "سباندريل_ارتشيتيكتوريس_وفورمير_وفورمير_ارتش": "spandrel.architectures.Uformer.UformerArch",
    "سباندريل_ارتشيتيكتوريس_وفورمير_وفورمير_ارتش_حمّل": "spandrel.architectures.Uformer.UformerArch.load",
    "سباندريل_ارتشيتيكتوريس_ومني_SR_ومني_SR_ارتش": "spandrel.architectures.OmniSR.OmniSRArch",
    "سباندريل_ارتشيتيكتوريس_ومني_SR_ومني_SR_ارتش_حمّل": "spandrel.architectures.OmniSR.OmniSRArch.load",
    "سباندريل_ارتشيتيكتوريس_يسرجان_يسرجان_ارتش": "spandrel.architectures.ESRGAN.ESRGANArch",
    "سباندريل_ارتشيتيكتوريس_يسرجان_يسرجان_ارتش_حمّل": "spandrel.architectures.ESRGAN.ESRGANArch.load",
    "سباندريل_وتيل_جلب_أول_تسلسل_فهرس": "spandrel.util.get_first_seq_index",
    "سباندريل_وتيل_جلب_بيكسيلشوفل_بارامس": "spandrel.util.get_pixelshuffle_params",
    "سباندريل_وتيل_جلب_تسلسل_طول": "spandrel.util.get_seq_len",
    "سباندريل_وتيل_جلب_سكال_اند_اوتبوت_تشانيلس": "spandrel.util.get_scale_and_output_channels",
    "سباندريل_وتيل_ستور_هيبيرباراميتيرس": "spandrel.util.store_hyperparameters",
    "سباندريل_وتيل_مفتاح_شرط": "spandrel.util.KeyCondition",
    "سباندريل_وتيل_مفتاح_شرط_يملك_أي": "spandrel.util.KeyCondition.has_any",
    "سباندريل_وتيل_مفتاح_شرط_يملك_كل": "spandrel.util.KeyCondition.has_all",
}

SPANDREL_CONSTS = {
}

IMPORT_MODULES = ['spandrel', 'spandrel.architectures.ATD', 'spandrel.architectures.AuraSR', 'spandrel.architectures.CRAFT', 'spandrel.architectures.Compact', 'spandrel.architectures.DAT', 'spandrel.architectures.DCTLSA', 'spandrel.architectures.DITN', 'spandrel.architectures.DRCT', 'spandrel.architectures.DRUNet', 'spandrel.architectures.DnCNN', 'spandrel.architectures.ESRGAN', 'spandrel.architectures.FBCNN', 'spandrel.architectures.FDAT', 'spandrel.architectures.FFTformer', 'spandrel.architectures.GFPGAN', 'spandrel.architectures.GRL', 'spandrel.architectures.HAT', 'spandrel.architectures.HVICIDNet', 'spandrel.architectures.IPT', 'spandrel.architectures.KBNet', 'spandrel.architectures.LaMa', 'spandrel.architectures.MMRealSR', 'spandrel.architectures.MixDehazeNet', 'spandrel.architectures.MoESR', 'spandrel.architectures.MoSR', 'spandrel.architectures.NAFNet', 'spandrel.architectures.OmniSR', 'spandrel.architectures.PLKSR', 'spandrel.architectures.RCAN', 'spandrel.architectures.RGT', 'spandrel.architectures.RealCUGAN', 'spandrel.architectures.RestoreFormer', 'spandrel.architectures.RetinexFormer', 'spandrel.architectures.SAFMN', 'spandrel.architectures.SAFMNBCIE', 'spandrel.architectures.SCUNet', 'spandrel.architectures.SPAN', 'spandrel.architectures.SeemoRe', 'spandrel.architectures.SwiftSRGAN', 'spandrel.architectures.Swin2SR', 'spandrel.architectures.SwinIR', 'spandrel.architectures.Uformer', 'spandrel.util']
IMPORT_CHECK = r"(?<![\w.])(?:spandrel)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SPANDREL_HELP = [
    "# spandrel - مكتبة spandrel للغة APL",
]

_SPANDREL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _spandrel_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SPANDREL_CONSTS:
        return SPANDREL_CONSTS[word]
    if word in SPANDREL_FUNCS:
        return SPANDREL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SPANDREL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SPANDREL_TOKEN.sub(_spandrel_replace, text)
