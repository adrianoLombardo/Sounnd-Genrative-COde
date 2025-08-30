import QtQuick 2.15
import QtQuick.Controls 2.15
import "../Theme.qml" as Theme

Item {
    id: root
    property real value: 0
    property real min: 0
    property real max: 1
    width: 120
    height: 60

    Canvas {
        id: canvas
        anchors.fill: parent
        onPaint: {
            var ctx = getContext("2d")
            ctx.clearRect(0, 0, width, height)
            ctx.lineWidth = 4
            ctx.strokeStyle = Theme.border
            ctx.beginPath()
            ctx.arc(width/2, height, width/2 - 4, Math.PI, 0)
            ctx.stroke()
            ctx.strokeStyle = Theme.teal
            var angle = Math.PI * (root.value - root.min) / (root.max - root.min)
            ctx.beginPath()
            ctx.arc(width/2, height, width/2 - 4, Math.PI, Math.PI + angle)
            ctx.stroke()
        }
    }

    MouseArea {
        anchors.fill: parent
        onPositionChanged: {
            var angle = Math.atan2(height - mouse.y, mouse.x - width / 2)
            angle = Math.max(0, Math.min(Math.PI, Math.PI - angle))
            root.value = root.min + angle / Math.PI * (root.max - root.min)
            canvas.requestPaint()
        }
        onPressed: positionChanged(mouse)
    }
}
