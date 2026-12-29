# RVE 2.4.4
### Added
 - PyTorch 2.15.0 (`+cu132`) as an installable option, paired with torch-tensorrt 2.15.0 and TensorRT 11.4.0.106 (`tensorrt_cu13` packages). TensorRT 11.5 is not compatible with torch-tensorrt 2.15.0 (requires `>=11.4,<11.5`). PyTorch 2.13 remains the default.
 - 2.15.0 / TRT 11.4 benchmarks faster engine builds (~37 s vs ~74 s on RTX 5060 Ti, RIFE 4.7 1080p) with equivalent steady-state throughput (~104 vs ~102 fps) compared to 2.13 / TRT 11.0.
# RVE 2.4.3
### Added
 - TensorRT Grid Sampler setting in Render Settings and `--tensorrt_grid_sampler` backend option (`auto` / `native` / `decomposed`): `auto` defaults to the native `grid_sampler` path on torch-tensorrt 2.13+ / TRT 11 and decomposed on older stacks; `native` / `decomposed` are debug overrides; `RVE_TRT_DECOMPOSE_GRIDSAMPLER=1` still forces decomposed. Engine cache uses `_gsnative` / `_gsdecomp`. Validated pixel-identical output vs decomposed on RIFE 4.7 (480x832, 1280x2218, dynamic shapes) and RIFE 4.26.heavy on RTX 5060 Ti.
 - Performance evaluation: backend logs setup/build/render/write timings, GPU memory, and throughput summaries; added `scripts/benchmark_grid_sampler.py` for multi-mode benchmarks and lossless output quality comparison (MAE/RMSE/max diff/PSNR).
### Fixed
 - Show paused render status and exclude pause time from FPS and ETA estimates.
 - Auto-updater now downloads the correct release asset names per platform/architecture (Windows portable, Linux portable x86_64/arm64, macOS x86_64/arm64) and handles macOS archives rooted under `dist/`.
 - CuPy dependency selection now checks the PyTorch CUDA backend instead of the backend name; CUDA 13 installs `cupy-cuda13x==14.3.0`, older CUDA installs `cupy-cuda12x==13.3.0`.
 - Uninstalling PyTorch/TensorRT backends now also removes `torchvision`, `torch-tensorrt`, `dllist`, and `psutil`.
 - TensorRT 11 installs now use the matching CUDA 13 TensorRT package family (`tensorrt_cu13*`).
 - Explicit `bfloat16` precision on TensorRT now resolves to fp16 when supported (fp32 fallback), matching documentation.
 - Home tab changelog priority uses the application version dynamically; release API requests have timeouts.
 - `scripts/test_version_speed.py` now targets this fork and checks out each tag before benchmarking.
 - macOS CI archives now use `REAL-Video-Enhancer/` as the archive root.
# RVE 2.4.2
### Added
 - PyTorch 2.13 (CUDA 13 / Blackwell / RTX 50-series) as an installable option, paired with TensorRT 11 and torch-tensorrt 2.13. Older PyTorch versions (2.9 / 2.8 / 2.6) remain selectable for older GPUs.
 - bfloat16 precision option. `auto` now uses bfloat16 on RTX 30-series/Ampere+ GPUs (same speed as fp16, better dynamic range for bright/HDR content) and fp16 elsewhere.
 - Decimal frame timestep support.
### Fixed
 - FFmpeg read randomly stopping mid-render (thanks @potocpav).
 - Vertical/rotated (iPhone) videos failing to render.
 - PySceneDetect misbehaving when restoration models are enabled.
 - Render thread crashes hanging the app (global thread exception handler).
 - Pause/resume race at startup with shared-memory pause block.
 - NCNN scale detection crashing on models without a scale in the filename.
 - Segmented scene detect only evaluating a fraction of the image.
 - NCNN upscale frames reporting the wrong (pre-scale) dimensions.
 - Progress/ETA undercounting frames and incorrect FPS after pausing.
 - PyInstaller build error on Python 3.11 (`backports` runtime import); `build.py` no longer force-recreates an existing venv.
 - TensorRT engine builds no longer fail on Ampere+/Blackwell GPUs when using `auto` precision (bf16 is not supported for TensorRT engines; `auto` now uses fp16 for the TensorRT backend, while bf16 remains available for the PyTorch backend).
 - RIFE TensorRT ghosting / checkerboard / white-patch artifacts on TRT 11 (Blackwell) fixed: engines are now built strict fp16 (no mixed-precision `use_explicit_typing`, which is broken for `grid_sample` upstream - pytorch/TensorRT#4074) and the warp keeps fp16 end-to-end.
 - macOS CI builds fixed (Homebrew tap trust + llvm linking).
 - GitHub Actions migrated to Node 24 runtimes.
### Changed
 - AV1 / AV1 NVENC quality presets adjusted.
 - Failed simple-install now exits instead of launching a broken UI.
 - App update checks, home-tab changelog, and backend downloads now use this fork's releases.
 - GitHub Actions CI fixed for this fork (builds Windows/Linux/macOS, publishes releases).
 - Windows installer (NSIS) version synced to 2.4.2.
 - Windows installer branded as LacklusterOpsec; start menu shortcut installed directly (no company subfolder).
 - TensorRT install is now version-matched to the selected PyTorch version (2.13 → TensorRT 11).
 - Performance: removed a global CUDA sync and redundant tensor clone per frame.
 - Performance: scene detection now downscales on the GPU.
 - Performance: output override scale resize moved off the CPU path.
 - Performance: NCNN fallback reuses its extractor.
# RVE 2.4.1
### Fixed
 - Sudo scene detect models on non-nvidia gpus.
# RVE 2.4.0
### Fixed
 - Automatic backend select failing on non-nvidia systems.
# RVE 2.3.9
### Added
 - AnimeSR
 - More encoding options.
 - Auto select best backend based on model and hardware.
 - Sudo Scene detect Models
 - Simple installation option.
 - Subtitle encoding options.
### Fixed
 - Random crash after rendering a few times.
### Changed
 - Backend changes.
 - Speed up HDR processing.
### Removed
 - VAAPI, AMF, Vulkan encoders. Too unstable and cannot easily support.
# RVE 2.3.8
### Added
 - Open output folder button
 - Cap output scale based on model scale
### Changed 
 - UI Tweaks
### Fixed
 - ROCm showing cuda on front end.
 - GMFSS not working
### Removed
 - GIMM.
 - locking the app to 1 instance.
# RVE 2.3.7
### Added:
 - PyTorch 2.9
 - Video Encoder Speed setting.
### Changed:
 - Force MacOS MPS to use PyTorch 2.9, as it should allow for uint16 support.
 - Better 10bit video support.
### Fixed:
 - Color shifting introduced in 2.3.6.
 - DRUNet error at some resolutions.
 - Adding to queue issues on MacOS.
 - Multiple subtitle videos causing issue with playback.
 - Settings not sticking after restart.
 - ROCm half precision not being detected.
# RVE 2.3.6
### Fixed:
 - Color shifting in well... everything.
 - MacOS MPS not working.
# RVE 2.3.5
- NOTE: Pre-releases are unstable, please use the stable build if you experience issues. 
        New features will be added to this release over time, the current changelog is not final.
### Added
 - Auto HDR mode.
 - Full HDR support with proper color encoding.
 - Full pytorch xpu Support.
 - Low storage warning when installing backends.
 - Thanks @adriabama06 for adding model name to video output, last input folder setting and fixing slo-mo mode data. 
 - IFRNet Pytorch
 - Denoise
### Changed
 - Added torch 2.8 as default, removed torch 2.7.
 - Bumped TensorRT to 10.12.
 - Limit release notes to 5 releases.
### Fixed
 - MacOS Arm now uses ARM version of FFMpeg
 - NCNN causing Win10 dump files to be created.
 - Tiling not working on restoration models.
 - Windows setup not installing for all users.
 - Some settings not saving after restart.
 - Some input files not working due to naming.
 - Insanely small amounts of color shifting when processing with rife pytorch/trt.
### Removed
 - ROCm override hack. (Manually set env vars)
 - Interpolation UHD Mode for RIFE.
# RVE 2.3.4
### Added
 - Decompress
 - Linux ARM support
### Fixed
 - Border Crop
 - Fixed Upscaling TRT again on windows.
# RVE 2.3.3
### Added
 - Batch input support.
 - Dynamic TensorRT engines. (Enabled by default, if the engine has issues please go to Settings -> Render Settings -> Uncheck TensorRT Dynamic Engine)
 - More RIFE Models.
 ### Fixed
 - Incorrect colors with some videos.
 - Incorrect RIFE 4K output
 - Upscaling TensorRT on Windows.
 - Upscaling Preview.
# RVE 2.3.2
### Added
 - Fallback to float32 if float16 does not work with custom arch.
### Fixed
 - TensorRT upscaling on windows due to PyTorch version. Please completely uninstall and reinstall if this issue impacts you.

# RVE 2.3.1
### Changed
 - Bump torch to 2.7.1
 - Patches for xpu (might work now)
### Removed
 - Fractional Interpolation.
### Fixed
 - Upscaling high ram usage.
 - Incorrect upscale override.
 - Slow upscale.
# RVE 2.3.0
### Added
 - PyTorch MPS Support for MacOS (Special thanks to Gold John King on RVE Discord for testing the code)
 - AniSD model suite.
### Changed
 - GUI Modifications.
 - Make torch 2.7 default, 2.6 now uses cuda 11.8
 - Improve Startup Time.
 - Update TensorRT to 10.10

### Fixed
 - Fixed ROCm installation not launching on linux.
 - Fix completely black output using specific resolutions with tensorrt. 
 - Fix auto cropping.

# RVE 2.2.5
 - Updates backend and python version.
 - Lock to make sure the app does not have duplicates open.
 - Switchable pytorch backend and version.
 - Blackwell GPU support. 
 - Selectable upscale scale independent of model scale.
 - Custom ffmpeg args in front end.
 - Windows installer.
### Changed
 - Installes to a preset directory, and updates python and backend dynamically.
 - Improved RIFE TensorRT speeds
 - Bump torch to 2.7
 - Bump ROCm to 6.3
 - Bump CUDA to 12.8
 - Enabled tensorrt and torch in flatpak.
 - No more terminal running when using RVE on windows.
### Fixed
 - Fixed HDR Mode
 
# RVE 2.2.0 
### Added
 - Hardware Encoding
 - Auto border cropping
 - GPU ID selection
 - Default video container setting
 - Batch input support
 - Full fallback on TRT upscaling, so the engine has the greatest chance of building correctly.
 - Additional Codec Support (Video, Audio, Subtitle)
 - Additional Animation and Realistic Models
 - Option to reencode audio, in case it has issues with output.
 - HDR Mode toggle (experimental)
### Changed
 - Adjusted dynamic scale.
 - Moved pausing to shared memory.
 - Changed checks on default output directory.
 - Optimized engine building for interpolate and upscale at the same time, should now use less VRAM.
 - Improved tooltips.
 - Adjusted default scene detect sensitivity to 3.5.
 - Bump torch to 2.6.0
 - Bump numpy to 2.2.2
 - Bump tensorrt to 10.7
### Fixed
 - Win10 tooltips and pop ups.
 - Issue when DAR is not equal to SAR (Thanks Yasand123).
   
# RVE 2.1.5
### Added
 - Stopping render, instead of having to kill the entire app.
 - More tiling options.
 - Better checks on imported models.
 - Subtitle passthrough.
 - Changelog view in home menu.
 - Upscale and Interpolate at the same time.
 - Sudo shuffle span for pytorch backend
 - [GIMM-VFI](https://github.com/GSeanCDAT/GIMM-VFI)
 - GMFSS Pro, which helps fix text warping.
 - SloMo mode
 - Ensemble for Pytorch/TensorRT interpolation.
 - Dynamic Optical Flow for Pytorch interpolation.
### Changed
 - Make RVE smaller by switching to pyside6-essentials. (thanks zeptofine!) 
 - Make GUI more compact.
 - Bump torch to 2.6.0-dev20241214.
 - Bump CUDA to 12.6
 - Remove CUDA install requirement for GMFSS
### Fixed
 - ROCm upscaling not working. 
# RVE 2.1.0
### Added
 - Custom Upscale Model Support (TensorRT/Pytorch/NCNN)
 - GMFSS
 - RIFE 4.25 (TensorRT/Pytorch/NCNN)
 - PySceneDetect for better scene change detections
 - More NCNN models
### Removed
 - MacOS Support fully, not coming back due to changes made by Apple.
### Changed
 - Simplified TensorRT Engine Building
 - Increased RIFE TensorRT speed
 - Better preview that pads instead of stretches
 - Updated PyTorch to 2.6.0.dev20241023
 - Updated TensorRT to 10.6
 - Naming scheme of upscaling models, should be easier to understand


