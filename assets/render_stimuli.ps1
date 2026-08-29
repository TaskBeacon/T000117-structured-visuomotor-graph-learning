param(
    [string]$OutputDirectory = $PSScriptRoot
)

$ErrorActionPreference = "Stop"
Add-Type -AssemblyName System.Drawing

$resolvedOutput = [System.IO.Path]::GetFullPath($OutputDirectory)
[System.IO.Directory]::CreateDirectory($resolvedOutput) | Out-Null

$items = @(
    @{ Name = "red_square_dots"; Color = "#E63732"; Shape = "square"; Pattern = "dots" },
    @{ Name = "red_square_stripes"; Color = "#E63732"; Shape = "square"; Pattern = "stripes" },
    @{ Name = "purple_square_dots"; Color = "#74439A"; Shape = "square"; Pattern = "dots" },
    @{ Name = "purple_square_stripes"; Color = "#74439A"; Shape = "square"; Pattern = "stripes" },
    @{ Name = "red_circle_dots"; Color = "#E63732"; Shape = "circle"; Pattern = "dots" },
    @{ Name = "red_circle_stripes"; Color = "#E63732"; Shape = "circle"; Pattern = "stripes" },
    @{ Name = "purple_circle_dots"; Color = "#74439A"; Shape = "circle"; Pattern = "dots" },
    @{ Name = "purple_circle_stripes"; Color = "#74439A"; Shape = "circle"; Pattern = "stripes" }
)

foreach ($item in $items) {
    $bitmap = New-Object System.Drawing.Bitmap 512, 512, ([System.Drawing.Imaging.PixelFormat]::Format32bppArgb)
    $graphics = [System.Drawing.Graphics]::FromImage($bitmap)
    $graphics.SmoothingMode = [System.Drawing.Drawing2D.SmoothingMode]::AntiAlias
    $graphics.Clear([System.Drawing.Color]::Transparent)

    $path = New-Object System.Drawing.Drawing2D.GraphicsPath
    if ($item.Shape -eq "square") {
        $path.AddRectangle((New-Object System.Drawing.RectangleF 76, 76, 360, 360))
    } else {
        $path.AddEllipse((New-Object System.Drawing.RectangleF 76, 76, 360, 360))
    }

    $colorBrush = New-Object System.Drawing.SolidBrush ([System.Drawing.ColorTranslator]::FromHtml($item.Color))
    $inkBrush = New-Object System.Drawing.SolidBrush ([System.Drawing.ColorTranslator]::FromHtml("#171717"))
    $outlinePen = New-Object System.Drawing.Pen ([System.Drawing.ColorTranslator]::FromHtml("#171717")), 12
    $graphics.FillPath($colorBrush, $path)
    $graphics.SetClip($path)

    if ($item.Pattern -eq "dots") {
        foreach ($x in @(146, 256, 366)) {
            foreach ($y in @(146, 256, 366)) {
                $graphics.FillEllipse($inkBrush, ($x - 28), ($y - 28), 56, 56)
            }
        }
    } else {
        foreach ($x in @(110, 182, 254, 326, 398)) {
            $graphics.FillRectangle($inkBrush, $x, 70, 30, 372)
        }
    }

    $graphics.ResetClip()
    $graphics.DrawPath($outlinePen, $path)
    $outputPath = [System.IO.Path]::Combine($resolvedOutput, "$($item.Name).png")
    $bitmap.Save($outputPath, [System.Drawing.Imaging.ImageFormat]::Png)

    $outlinePen.Dispose()
    $inkBrush.Dispose()
    $colorBrush.Dispose()
    $path.Dispose()
    $graphics.Dispose()
    $bitmap.Dispose()
}
