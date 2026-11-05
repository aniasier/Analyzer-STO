import os

import numpy as np
from loader import *
from plotter import *
from routines import *

def main():
    dir = '/home/alina/Documents/Results/STO-self-focusing/oct/sigma_init'
    # dir = '/home/alina/Documents/Results/STO-self-focusing/n0'
    # dir = '/home/alina/Documents/Results/STO-self-focusing/nowe_wykresy/test/ntrapped'
    dir = '/home/alina/Documents/STO-self_focusing/data/actualne'
    # dir700 = '/home/alina/Documents/STO-self_focusing/data/700'
    # dir = '/home/alina/Documents/Results/STO-self-focusing/test/RUN_sigma_1.0/data'
    # dir = '/home/alina/Documents/Results/STO-self-focusing/model1/n0/RUN_n0_trapped_3.0/data'

    # folders = [1000, 1500, 2000, 2500, 3000, 3500, 4000, 4500, 5000]
    # check_epsilon(dir, folders)
    # sigmas = range(1, 13)
    # colors = plt.get_cmap("inferno")(np.linspace(0.12, 0.95, len(sigmas)))
    # fig, ax = plt.subplots()

    # for sigma, color in zip(sigmas, colors):
    #     filepath = (
    #         f"{dir}/RUN_sigma_{sigma:.1f}/data/"
    #         "density_final_crossection_x.dat"
    #     )
    #     data = load_file(filepath)
    #     ax.plot(data["z"], data["fun"], color=color, label=f"sigma {sigma}")

    # ax.set_xlabel("x (nm)")
    # ax.set_ylabel("Density")
    # ax.set_title("Density Cross-sections")
    # # ax.legend(title="Sigma", ncol=2)
    # ax.grid(True, linestyle="--", alpha=0.35)
    # fig.tight_layout()

    # output_dir = f"{dir}/plots"
    # os.makedirs(output_dir, exist_ok=True)
    # fig.savefig(f"{output_dir}/density_crosssections_sigma_1-12.png", dpi=300)
    # plt.show()


    max_iter = 13
    # size_in_m(dir)
    # var_tab = [1.,1.55, 2.1, 2.65, 3.2, 3.75, 4.3, 4.85, 5.4, 5.95, 6.5, 7.05, 7.6, 8.15, 8.7, 9.25, 9.8, 10.35, 10.9, 11.45, 12]
    var_tab = [1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 7.0, 8.0, 9.0, 10.0, 11.0, 12.0]
    # var_tab = [1. , 1.2, 1.4, 1.6, 1.8, 2. , 2.2, 2.4, 2.6, 2.8, 3. , 3.2, 3.4, 3.6, 3.8, 4. , 4.2, 4.4, 4.6, 4.8, 5.]
    var_name = 'sigma'
    # init_vs_final_size_xy(dir, var_tab, var_name)
    # init_vs_final_size_xy(dir, var_tab, var_name)
    # init_vs_final_size_z(dir, var_tab, var_name)
    check_final(dir)
    # default(dir, max_iter)
    # full_checking(dir, max_iter)
    # potential_check(dir, max_iter)
    # for i in range(1,10):
    #     df = load_2D_map(f"{dir}/density_xy_{i}.dat")
    #     plot_2D_map(df, f"{dir}/plots/density_xy_{i}", f"iter {i} density (xy)")

if __name__ == "__main__":
    main()
