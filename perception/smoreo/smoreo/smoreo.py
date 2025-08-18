"""
Smoreo class which predicts the cone position using only
information found in the bounding box extracted from yolo
"""
from typing import Dict, Any
import numpy as np
import numpy.typing as npt
from asurt_msgs.msg import LandmarkArray, Landmark
import logging
import math
logging.basicConfig(
    level=logging.DEBUG,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)
class Smoreo:
    """
    This class contains the main functionality of smoreo
    A pipeline to predict 3d positions of cones using the bounding
    boxes positions only.
    """

    def __init__(self, params: Dict[str, Any]
                 , frameId: str
                 ):
        self.params: Dict[str, Any]
        self.updateParams(params)
        self.allLandMarks = LandmarkArray()
        self.allLandMarks.header.frame_id = frameId
        logger.debug(f"Initialized with frameId: {frameId} and params: {params}")
    def updateParams(self, params: Dict[str, Any]) -> None:
        """
        Update params of the system from the ros parameters server

        Parameters:
        ------------
        params: Dict[str,Any]
            parameters obtained from the ros parameter server.
        Returns:
        -----------
        None
        """
        logger.info("Updating params")
        try:
            for key, value in params.items():
                if key in [
                    "cut_off_y",
                    "camera_height_from_ground",
                    "cx",
                    "cy",
                    "f",
                    "cone_height",
                ]:
                    assert isinstance(value, float)
            for key in [
                "cut_off_y",
                "camera_height_from_ground",
                "cx",
                "cy",
                "f",
                "worldCords_inCamera",
                "cone_height",
            ]:
                assert key in params
        except Exception as exp:
            logger.error("Parameter validation failed", exc_info=True)
            errMsg = "smoreo: ensure all the required parameters are provided \n \
                       - cut_off_y \n\
                       - camera_height_from_ground \n\
                       - worldCords_inCamera \n\
                       - cx \n\
                       - cy \n\
                       - f \n\
                       - cone_height"
            raise TypeError(errMsg) from exp
        self.params = params

    def filterNearBoxes(self, bboxCy: float,node:None) -> bool:
        """
        Filter boxes that are close to the car, since their base
        will mostly be behind the car tires which will lead to
        unaccurate bounding box.

        Parameters:
        ----------
        bboxCy (float):
            y cordinate of the bbox center

        Returns:
        --------
        cutOf (bool):
            Whether to consider this bounding box or not
        """
        logger.debug(f"Filtering box with bboxCy: {bboxCy}")
        try:
            assert isinstance(bboxCy, float)
        except Exception as exp:
            logger.error("bboxCy must be a float", exc_info=True)
            raise TypeError("smoreo: bboxCy must be a float") from exp
        
        cut_off = self.params["cut_off_y"]
        logger.debug(f"Box filter check: bboxCy={bboxCy} < cut_off={cut_off} => {bboxCy < cut_off}")
        
        if bboxCy > cut_off:
            return False
        return True

    def addToLandmarkArray(
        self, pose: npt.NDArray[np.float32], box: npt.NDArray[np.float64], node:None
    ) -> None:
        """
        Create landmark object for the passed cone
        and append them to a landmark array.

        Parameters:
        ----------
        pose (ndArray(1,3)):
            Predicted cone position.
        box (ndArray(6,1)):
            bounding box for predicted cone consisting
            of (h,w,cy,cx,id,type,classProb)

        Returns:
        --------
        None
        """
        logger.debug(f"Adding pose: {pose}, box: {box} to LandmarkArray")
        if not isinstance(pose, np.ndarray) or not isinstance(box, np.ndarray):
            logger.error("Pose and bounding box must be numpy arrays")
            raise TypeError("smoreo: pose and bounding box must be numpy arrays")
        if not pose.shape == (1, 3) or not box.shape == (12,):
            logger.error(f"Invalid shape for pose or box. Pose shape: {pose.shape}, Box shape: {box.shape}")
            raise ValueError(
                "smoreo: pose must be a 1x3 array and bounding box must be a 7x1 array"
            )
        cone = Landmark()
        cone.position.x = pose[0][0]
        cone.position.y = pose[0][1]
        cone.position.z = pose[0][2]
        cone.identifier = int(box[4])
        cone.type = int(box[5])
        cone.probability = box[6]

        self.allLandMarks.landmarks.append(cone)
        logger.info(f"Landmark added: {cone}")

    def predictLandmarks(self,node, bboxes: npt.NDArray[np.float64]) -> LandmarkArray:
        """
        Uses the bounding boxes to estimate a
        3d position for every box by dynamically projecting
        their base or top depending on bounding box position in the image.

        parameters
        ----------
        bboxes: ndArray
            bounding boxes found in image with shape => #boxes x 6 (#boxes,h,w,cy,cx,id,classProb)

        Returns
        ------
        array: LandmarkArray
            3d position per bounding box
        """
        logger.info("Predicting landmarks")
        logger.debug(f"Bounding boxes input: {bboxes}")
        poses = []
        self.allLandMarks.landmarks = []
        cameraHeight = self.params["camera_height_from_ground"]
        orange_flag=False
        large_flag = False
        for box in bboxes:
            # bboxH, _, bboxCy, bboxCx, _, _, _ = box
            bboxH,bboxCy,bboxCx,_,_,_,_,_,_ ,_,_,_ = box
            if self.filterNearBoxes(float(bboxCy),node):
                x = bboxCx - self.params["cx"]
                yBottom = bboxCy + bboxH // 2 - self.params["cy"] #axis from top
                #yBottom = -(bboxCy + bboxH // 2 - self.params["cy"]) #axis from bottom
                cy = self.params["cy"]
                logger.info(f"bboxCy + bboxH // 2 - cy ={bboxCy}+{bboxH}//2-{cy}={yBottom}")
                yTop = bboxCy - bboxH // 2 - self.params["cy"] #axis from top 
                #yTop = -(bboxCy - bboxH // 2 - self.params["cy"]) #axis from bottom

                logger.info(f"bboxCy - bboxH //2 - cy = {bboxCy}-{bboxH}//2-{cy}={yTop}")
                logger.info(f"|ybottom|>|ytop|={abs(yBottom)>abs(yTop)}")
                if abs(yBottom) > abs(yTop):
                    # This means it's better to use the bottom of the cone
                    logger.info("using bottom for tparm")
                    tParam = cameraHeight / (yBottom + 1e-6)
                    logger.info(f"tparm = camerahieght /(yBottom + 1e-6) = {cameraHeight}/({yBottom} + {1e-6}= {tParam})")
                else:
                    # This means it's better to use the top of the cone
                    tParam = (cameraHeight - self.params["cone_height"]) / (yTop + 1e-6)
                logger.info(f"tparam = {tParam} yBottom = {yBottom} yTop = {yTop}")
                logger.info(f">>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>> x {x}")
                logger.info(f">>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>> ytop {yTop}")
                if tParam < 0:
                    logger.warning("Negative tParam, skipping box")
                    continue
                pose = np.asarray([ -1*x * tParam,yTop * tParam, self.params["f"] * tParam])
                pose = self.params["worldCords_inCamera"].T @ pose.T
                pose = pose.reshape(1, 3)
                self.addToLandmarkArray(pose, box,node)
                poses.append(pose)
                if box[5] == 2 and self.calculate_distance(pose)<=1.1:
                    orange_flag = True
                if box[5] == 3 and self.calculate_distance(pose)<=1.1:
                    large_flag = True
        logger.info("Landmarks prediction completed")
        return self.allLandMarks,orange_flag, large_flag
    
    
    def calculate_distance(self, pose)-> float : 
        x=pose[0][0]
        y=pose[0][1]
        distance = math.sqrt(math.pow(x,2)+math.pow(y,2))
        return distance

    '''def predictWithBase(self, bboxes: npt.NDArray[np.float64]) -> LandmarkArray:
        """
        Uses the bounding boxes bases to estimate a
        3d position for every box by projecting their base on the ground.

        parameters
        ----------
        bboxes: ndArray
            bounding boxes found in image with shape => #boxes x 6 (#boxes,h,w,cy,cx,id,classProb)

        Returns
        ------
        array: LandmarkArray
            3d position per bounding box
        """
        logger.info("Predicting landmarks using base projection")
        logger.debug(f"Bounding boxes input: {bboxes}")
        poses = []
        self.allLandMarks.landmarks = []
        cameraHeight = self.params["camera_height_from_ground"]
        for box in bboxes:
            bboxH, _, bboxCy, bboxCx, _, _, _ = box
            if self.filterNearBoxes(float(bboxCy)):
                x = bboxCx - self.params["cx"]
                yBottom = bboxCy + bboxH // 2 - self.params["cy"]
                tOne = cameraHeight / (yBottom + 1e-6)
                baseProjection = np.asarray(
                    [-1*x * tOne,-1* yBottom * tOne, self.params["f"] * tOne]
                ).reshape(1, 3)
                pose = baseProjection
                pose = self.params["worldCords_inCamera"].T @ pose.T
                pose = pose.reshape(1, 3)
                self.addToLandmarkArray(pose, box)
                poses.append(pose.reshape(1, 3))
        logger.info("Base projection landmarks prediction completed")
        return self.allLandMarks

    def predictWithTop(self, bboxes: npt.NDArray[np.float64]) -> LandmarkArray:
        """
        Uses the bounding boxes to estimate a
        3d position for every box by projecting their top
        on the physical cone height.

        parameters
        ----------
        bboxes: ndArray
            bounding boxes found in image with shape => #boxes x 5 (#boxes,h,w,cy,cx,id)
        Returns
        ------
        array: LandmarkArray
            3d position per bounding box
        """
        logger.info("Predicting landmarks using top projection")
        logger.debug(f"Bounding boxes input: {bboxes}") 
        poses = []
        self.allLandMarks.landmarks = []
        cameraHeight = self.params["camera_height_from_ground"]
        for box in bboxes:
            bboxH, _, bboxCy, bboxCx, _, _, _ = box
            if self.filterNearBoxes(bboxCy):
                x = bboxCx - self.params["cx"]
                yTop = bboxCy - bboxH // 2 - self.params["cy"]
                tTwo = (cameraHeight - self.params["cone_height"]) / yTop
                topProjection = np.asarray(
                    [-1*x * tTwo, -1*yTop * tTwo, self.params["f"] * tTwo]
                ).reshape(1, 3)
                pose = topProjection
                pose = self.params["worldCords_inCamera"].T @ pose.T
                pose = pose.reshape(1, 3)
                self.addToLandmarkArray(pose, box)
                poses.append(pose.reshape(1, 3))
        logger.info("Top projection landmarks prediction completed")
        return self.allLandMarks'''
