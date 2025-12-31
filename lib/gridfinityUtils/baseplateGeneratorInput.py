import adsk.core, adsk.fusion, traceback

from . import const

class BaseplateGeneratorInput():
    def __init__(self):
        self.hasMagnetCutouts = False
        self.hasScrewHoles = False
        self.screwHolesDiameter = const.DIMENSION_SCREW_HOLE_DIAMETER
        self.screwHeadCutoutDiameter = const.DIMENSION_SCREW_HEAD_CUTOUT_DIAMETER
        self.magnetCutoutsDiameter = const.DIMENSION_MAGNET_CUTOUT_DIAMETER
        self.magnetCutoutsDepth = const.DIMENSION_MAGNET_CUTOUT_DEPTH
        self.hasSkeletonizedBottom = True
        self.bottomExtensionHeight = const.BASEPLATE_EXTRA_HEIGHT
        self.xyClearance = const.BIN_XY_CLEARANCE
        self.binZClearance = const.BASEPLATE_BIN_Z_CLEARANCE
        self.connectionScrewHolesDiameter = const.DIMENSION_PLATE_CONNECTION_SCREW_HOLE_DIAMETER
        self.cornerFilletRadius = const.BIN_CORNER_FILLET_RADIUS
        self.hasClipRecesses = False
        self.generateClipPieces = False
        self.clipRecessWidth = const.BASEPLATE_CLIP_RECESS_WIDTH
        self.clipRecessLength = const.BASEPLATE_CLIP_RECESS_LENGTH
        self.clipRecessDepth = const.BASEPLATE_CLIP_RECESS_DEPTH
        self.clipInnerGap = const.BASEPLATE_CLIP_INNER_GAP
        self.clipWallThickness = const.BASEPLATE_CLIP_WALL_THICKNESS
        self.clipHeight = const.BASEPLATE_CLIP_HEIGHT
        self.clipLength = const.BASEPLATE_CLIP_LENGTH

    @property
    def baseWidth(self) -> float:
        return self._baseWidth

    @baseWidth.setter
    def baseWidth(self, value: float):
        self._baseWidth = value

    @property
    def baseLength(self) -> float:
        return self._baseLength

    @baseLength.setter
    def baseLength(self, value: float):
        self._baseLength = value

    @property
    def baseplateWidth(self) -> float:
        return self._baseplateWidth

    @baseplateWidth.setter
    def baseplateWidth(self, value: float):
        self._baseplateWidth = value

    @property
    def baseplateLength(self) -> float:
        return self._baseplateLength

    @baseplateLength.setter
    def baseplateLength(self, value: float):
        self._baseplateLength = value

    @property
    def cornerFilletRadius(self) -> float:
        return self._cornerFilletRadius

    @cornerFilletRadius.setter
    def cornerFilletRadius(self, value: float):
        self._cornerFilletRadius = value

    @property
    def xyClearance(self) -> float:
        return self._xyClearance

    @xyClearance.setter
    def xyClearance(self, value: float):
        self._xyClearance = value

    @property
    def binZClearance(self) -> float:
        return self._binZClearance

    @binZClearance.setter
    def binZClearance(self, value: float):
        self._binZClearance = value

    @property
    def hasExtendedBottom(self) -> bool:
        return self._hasExtendedBottom

    @hasExtendedBottom.setter
    def hasExtendedBottom(self, value: bool):
        self._hasExtendedBottom = value

    @property
    def bottomExtensionHeight(self) -> bool:
        return self._bottomExtensionHeight

    @bottomExtensionHeight.setter
    def bottomExtensionHeight(self, value: bool):
        self._bottomExtensionHeight = value

    @property
    def hasSkeletonizedBottom(self) -> bool:
        return self._hasSkeletonizedBottom

    @hasSkeletonizedBottom.setter
    def hasSkeletonizedBottom(self, value: bool):
        self._hasSkeletonizedBottom = value

    @property
    def hasScrewHoles(self) -> bool:
        return self._hasScrewHoles

    @hasScrewHoles.setter
    def hasScrewHoles(self, value: bool):
        self._hasScrewHoles = value

    @property
    def hasPadding(self) -> bool:
        return self._hasPadding

    @hasPadding.setter
    def hasPadding(self, value: bool):
        self._hasPadding = value

    @property
    def paddingLeft(self) -> float:
        return self._paddingLeft

    @paddingLeft.setter
    def paddingLeft(self, value: float):
        self._paddingLeft = value

    @property
    def paddingTop(self) -> float:
        return self._paddingTop

    @paddingTop.setter
    def paddingTop(self, value: float):
        self._paddingTop = value

    @property
    def paddingRight(self) -> float:
        return self._paddingRight

    @paddingRight.setter
    def paddingRight(self, value: float):
        self._paddingRight = value

    @property
    def paddingBottom(self) -> float:
        return self._paddingBottom

    @paddingBottom.setter
    def paddingBottom(self, value: float):
        self._paddingBottom = value

    @property
    def hasConnectionHoles(self) -> bool:
        return self._hasConnectionHoles

    @hasConnectionHoles.setter
    def hasConnectionHoles(self, value: bool):
        self._hasConnectionHoles = value

    @property
    def connectionScrewHolesDiameter(self) -> float:
        return self._connectionScrewHolesDiameter

    @connectionScrewHolesDiameter.setter
    def connectionScrewHolesDiameter(self, value: float):
        self._connectionScrewHolesDiameter = value

    @property
    def screwHolesDiameter(self) -> float:
        return self._screwHolesDiameter

    @screwHolesDiameter.setter
    def screwHolesDiameter(self, value: float):
        self._screwHolesDiameter = value

    @property
    def screwHeadCutoutDiameter(self) -> float:
        return self._screwHeadCutoutDiameter

    @screwHeadCutoutDiameter.setter
    def screwHeadCutoutDiameter(self, value: float):
        self._screwHeadCutoutDiameter = value

    @property
    def hasMagnetCutouts(self) -> bool:
        return self._hasMagnetCutouts

    @hasMagnetCutouts.setter
    def hasMagnetCutouts(self, value: bool):
        self._hasMagnetCutouts = value

    @property
    def magnetCutoutsDiameter(self) -> float:
        return self._magnetCutoutsDiameter

    @magnetCutoutsDiameter.setter
    def magnetCutoutsDiameter(self, value: float):
        self._magnetCutoutsDiameter = value

    @property
    def magnetCutoutsDepth(self) -> float:
        return self._magnetCutoutsDepth

    @magnetCutoutsDepth.setter
    def magnetCutoutsDepth(self, value: float):
        self._magnetCutoutsDepth = value

    @property
    def hasClipRecesses(self) -> bool:
        return self._hasClipRecesses

    @hasClipRecesses.setter
    def hasClipRecesses(self, value: bool):
        self._hasClipRecesses = value

    @property
    def generateClipPieces(self) -> bool:
        return self._generateClipPieces

    @generateClipPieces.setter
    def generateClipPieces(self, value: bool):
        self._generateClipPieces = value

    @property
    def clipRecessWidth(self) -> float:
        return self._clipRecessWidth

    @clipRecessWidth.setter
    def clipRecessWidth(self, value: float):
        self._clipRecessWidth = value

    @property
    def clipRecessLength(self) -> float:
        return self._clipRecessLength

    @clipRecessLength.setter
    def clipRecessLength(self, value: float):
        self._clipRecessLength = value

    @property
    def clipRecessDepth(self) -> float:
        return self._clipRecessDepth

    @clipRecessDepth.setter
    def clipRecessDepth(self, value: float):
        self._clipRecessDepth = value

    @property
    def clipInnerGap(self) -> float:
        return self._clipInnerGap

    @clipInnerGap.setter
    def clipInnerGap(self, value: float):
        self._clipInnerGap = value

    @property
    def clipWallThickness(self) -> float:
        return self._clipWallThickness

    @clipWallThickness.setter
    def clipWallThickness(self, value: float):
        self._clipWallThickness = value

    @property
    def clipHeight(self) -> float:
        return self._clipHeight

    @clipHeight.setter
    def clipHeight(self, value: float):
        self._clipHeight = value

    @property
    def clipLength(self) -> float:
        return self._clipLength

    @clipLength.setter
    def clipLength(self, value: float):
        self._clipLength = value
