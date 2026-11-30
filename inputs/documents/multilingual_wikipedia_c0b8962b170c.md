---
url: https://zh.wikipedia.org/w/index.php?title=OptiX&oldid=95906171
published: 2026-11-29T16:10:49+00:00
source: wikipedia
domain: multilingual
license: CC-BY-SA-4.0
---

# OptiX

**OptiX**（**OptiX Application Acceleration Engine**）是美国英伟达公司开发的一种光线追踪API，最初于2009年前后开发。其计算任务通过CUDA引入的低层或高层API卸载到GPU。CUDA仅适用于英伟达的图形产品。Nvidia OptiX是NVIDIA GameWorks的一部分。OptiX是一种高层、“面向算法”的API，这意味着它旨在封装包含光线追踪在内的整个算法，而不仅是光线追踪本身。这样设计是为了让OptiX引擎能够以极大的灵活性执行更大的算法，而无需修改应用端。

通常，电子游戏使用光栅化而非光线追踪进行渲染。

据英伟达称，OptiX的设计足够灵活，可用于“程序化定义和混合渲染方案”。除计算机图形学渲染外，OptiX还可用于光学和声学设计、辐射与电磁研究、人工智能查询以及碰撞分析。

## 使用OptiX进行光线追踪

OptiX的工作方式是使用用户提供的指令（以CUDA内核的形式），规定光线在特定情况下应如何行动，以模拟完整的追踪过程。

一条光线（也可能是其他类型的射线）击中某个表面时，其行为可能与击中另一个表面时不同；OptiX允许用用户提供的程序自定义这些命中条件。这些程序用CUDA C或直接用PTX代码编写，并在被OptiX引擎使用时链接在一起。

要使用OptiX，系统必须具有支持CUDA的GPU，并安装CUDA工具包。

在光线追踪应用中使用OptiX引擎通常涉及以下步骤：

- 定义光线生成程序（例如，光线可以平行发射、以透视方式发射，或像梯度场一样发射）、光线未命中程序（当光线未与任何物体相交时）、可选的异常程序（当光线因某种原因无法发射时）、包围盒程序（为给定物体提供包围盒相交测试的程序）以及相交程序。

这些程序的若干示例随程序的SDK提供。

```
// 使用OptiX API的示例代码 //

/* 光线生成程序 */
rtProgramCreateFromPTXFile( *context, path_to_ptx, "pinhole_camera", &ray_gen_program );
rtContextSetRayGenerationProgram( *context, 0, ray_gen_program );

/* 未命中程序 */
rtProgramCreateFromPTXFile( *context, path_to_ptx, "miss", &miss_program );
rtContextSetMissProgram( *context, 0, miss_program );

/* 包围盒与相交程序 */
rtProgramCreateFromPTXFile( context, path_to_ptx, "box_bounds", &box_bounding_box_program );
rtGeometrySetBoundingBoxProgram( *box, box_bounding_box_program );
rtProgramCreateFromPTXFile( context, path_to_ptx, "box_intersect", &box_intersection_program );
rtGeometrySetIntersectionProgram( *box, box_intersection_program );
```

包围盒程序用于定义包围体，以便在加速结构中加速光线追踪过程，例如k-d树或包围体层次结构。

- 创建材质的任意命中和最近命中程序：这两个程序决定光线遇到第一个交点（最近命中）或一般交点（任意命中）时的行为。

```
// 使用OptiX API的示例代码 //

rtProgramCreateFromPTXFile( context, path_to_ptx, "closest_hit_radiance", &closest_hit_program );
rtProgramCreateFromPTXFile( context, path_to_ptx, "any_hit_shadow", &any_hit_program );

/* 将最近命中程序和任意命中程序与材质关联 */
rtMaterialCreate( context, material );
rtMaterialSetClosestHitProgram( *material, 0, closest_hit_program );
rtMaterialSetAnyHitProgram( *material, 1, any_hit_program );
```

- 定义缓冲区，即可能在所提供程序内部使用的变量。缓冲区是允许主机代码（即普通CPU代码）与设备代码（即在GPU上执行的代码）相互通信的内存区域；变量则是OptiX内部通过缓冲区来回传输数据的通信方式。
- 定义由几何对象、组、选择器和其他节点构成的OptiX层次结构，以生成待渲染整个场景的树状图。

为了渲染复杂场景，或为任意光线追踪不同路径，OptiX利用英伟达CUDA平台发挥GPGPU计算能力。 由于发射光线并设定其行为的过程高度可定制，OptiX也可用于光线追踪之外的各种其他应用。

## OptiX Prime

从OptiX 3.5.0开始，套件中新增了第二个库OptiX Prime，旨在提供快速的低层API，用于光线追踪——构建加速结构、遍历加速结构，以及进行光线-三角形相交计算。当系统中找不到兼容GPU时，Prime还提供CPU回退方案。与OptiX不同，Prime不是可编程API，因此不支持自定义的非三角形图元和着色。由于不可编程，OptiX Prime无法封装包含光线追踪在内的整个算法。因此，Prime无法为新GPU重新编译算法、针对性能重构计算，也无法使用Quadro VCA等网络设备。

## 使用OptiX的软件

- Blender自2.81版本起支持OptiX（2.92版本中为7.1）
- Blender插件D-NOISE使用OptiX二进制文件进行AI加速降噪
- 在SIGGRAPH 2011上，Adobe在面向动态图形的GPU光线追踪技术演示中展示了OptiX。
- 在SIGGRAPH 2013上，OptiX出现在皮克斯的实时GPU光照预览工具中。
- OptiX已与PhysX及其他由CUDA驱动的图形引擎和框架一起集成到GameWorks开发者库中。
- Adobe After Effects CC
- Daz Studio自集成Iray起曾支持OptiX Prime加速，但该支持在4.12.1.8版本中被移除
- Luxrender 2.5：最高可加速600%
