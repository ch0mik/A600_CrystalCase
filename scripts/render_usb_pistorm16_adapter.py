"""Render the left DXF panel with the user's USB bracket. Requires VTK and Shapely 2.1."""
import argparse
from pathlib import Path

import shapely as sh
import vtk
from validate_5mm import DXF, ROOT, profiles


def solid(shape, y, depth, colour, metal=False):
    points = vtk.vtkPoints()
    cells = vtk.vtkCellArray()
    for triangle in sh.get_parts(sh.constrained_delaunay_triangles(shape)):
        cells.InsertNextCell(3)
        for x, z in list(triangle.exterior.coords)[:3]:
            cells.InsertCellPoint(points.InsertNextPoint(x, y, z))
    surface = vtk.vtkPolyData()
    surface.SetPoints(points)
    surface.SetPolys(cells)
    clean = vtk.vtkCleanPolyData()
    clean.SetInputData(surface)
    extrude = vtk.vtkLinearExtrusionFilter()
    extrude.SetInputConnection(clean.GetOutputPort())
    extrude.SetExtrusionTypeToVectorExtrusion()
    extrude.SetVector(0, depth, 0)
    add(extrude, colour, metal)


def add(source, colour, metal=False):
    normals = vtk.vtkPolyDataNormals()
    normals.SetInputConnection(source.GetOutputPort())
    normals.AutoOrientNormalsOn()
    normals.SetFeatureAngle(38)
    mapper = vtk.vtkPolyDataMapper()
    mapper.SetInputConnection(normals.GetOutputPort())
    actor = vtk.vtkActor()
    actor.SetMapper(mapper)
    prop = actor.GetProperty()
    prop.SetColor(*(v / 255 for v in vtk.vtkNamedColors().HTMLColorToRGB(colour)))
    prop.SetAmbient(.22)
    prop.SetDiffuse(.82)
    prop.SetSpecular(.55 if metal else .09)
    prop.SetSpecularPower(24)
    renderer.AddActor(actor)


def scene(path):
    panel, card, usb, *mounts = profiles(DXF/'5mm/common/05_left_pcmcia_3mm.dxf')
    solid(sh.difference(panel, sh.union_all([card, usb, *mounts])), -3, 3, '#72b6c8')
    centre = usb.centroid
    reader = vtk.vtkSTLReader()
    reader.SetFileName(str(path))
    reader.Update()
    bounds = reader.GetOutput().GetBounds()
    assert all(abs(a-b)<.01 for a,b in zip(bounds, (-25,25,0,24.9,0,13.4)))
    shift = vtk.vtkTransform()
    shift.Translate(centre.x, 0, centre.y-8.85)
    positioned = vtk.vtkTransformFilter()
    positioned.SetInputConnection(reader.GetOutputPort())
    positioned.SetTransform(shift)
    add(positioned, '#fa963e')
    # Simplified M3x10 fasteners with 0.5 mm washers and nuts across flats 5.5.
    for hole in mounts:
        c = hole.centroid
        def disk(radius):
            return c.buffer(radius, quad_segs=24)
        nut = sh.Polygon([(c.x+dx, c.y+dz) for dx,dz in
                          [(3.175,0),(1.588,2.75),(-1.588,2.75),(-3.175,0),
                           (-1.588,-2.75),(1.588,-2.75)]])
        solid(nut-disk(1.5), 3.7, 2.4, '#dfae51', True)
        solid(disk(1.5), -3.5, 10, '#909ca8', True)
        solid(disk(3.5)-disk(1.6), -3.5, .5, '#d7e3ed', True)
        solid(disk(2.75), -5.3, 1.8, '#495368', True)
        solid(c.buffer(1.15, quad_segs=2), -5.32, .02, '#101725')
    return centre.x, panel.centroid.x


def render(key, eye, target, scale):
    camera = renderer.GetActiveCamera()
    camera.SetPosition(*eye)
    camera.SetFocalPoint(*target)
    camera.SetViewUp(0, 0, 1)
    camera.ParallelProjectionOn()
    camera.SetParallelScale(scale)
    renderer.ResetCameraClippingRange()
    window.Render()
    image = vtk.vtkWindowToImageFilter()
    image.SetInput(window)
    image.ReadFrontBufferOff()
    writer = vtk.vtkPNGWriter()
    writer.SetInputConnection(image.GetOutputPort())
    writer.SetFileName(str(ROOT/'renders/5mm'/f'usb_pistorm16_adapter_{key}.png'))
    writer.Write()


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('stl', type=Path, nargs='?',
                        default=ROOT/'stl/usb_pistorm16_adapter/USB_Pistrom16_Bottom.stl')
    renderer = vtk.vtkRenderer()
    renderer.SetBackground(.055,.105,.17)
    renderer.SetBackground2(.18,.27,.36)
    renderer.GradientBackgroundOn()
    renderer.UseSSAOOn()
    renderer.SetSSAORadius(3)
    renderer.SetSSAOBias(.08)
    renderer.SetSSAOKernelSize(32)
    renderer.SSAOBlurOn()
    lights = vtk.vtkLightKit()
    lights.SetKeyLightIntensity(.82)
    lights.AddLightsToRenderer(renderer)
    window = vtk.vtkRenderWindow()
    window.SetOffScreenRendering(1)
    window.SetSize(1600, 880)
    window.SetMultiSamples(0)
    window.AddRenderer(renderer)
    x, mid = scene(parser.parse_args().stl)
    render('outside', (mid,-130,36), (mid,0,36), 61)
    render('inside', (x+55,124,67), (x,7,36), 23)
    window.Finalize()
