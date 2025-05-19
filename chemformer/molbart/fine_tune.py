import time
from omegaconf import OmegaConf
import hydra
import torch
import utils.data_utils as util
from models import Chemformer


@hydra.main(version_base=None, config_path="config", config_name="fine_tune")
def main(args):
    OmegaConf.set_struct(args, False)  # disables struct mode
    args.data_device = "cuda" if torch.cuda.is_available() else "cpu"
    args.device = "cuda" if torch.cuda.is_available() else "cpu"
    OmegaConf.set_struct(args, True)  # optionally re-enable struct mode


    util.seed_everything(args.seed)
    print("Fine-tuning CHEMFORMER.")
    chemformer = Chemformer(args)
    t0 = time.time()
    chemformer.fit()
    t_fit = time.time() - t0
    print(f"Training complete, time: {t_fit}")
    print("Done fine-tuning.")
    return


if __name__ == "__main__":
    main()
